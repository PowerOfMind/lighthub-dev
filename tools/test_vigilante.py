#!/usr/bin/env python3
"""Pruebas del vigilante, sin red. Uso: python tools/test_vigilante.py"""
import json
import tempfile
import unittest
from pathlib import Path

import check_updates as v


class Vigilante(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        (self.root / "data").mkdir()
        (self.root / "content/en").mkdir(parents=True)
        for f in ("content/a.md", "content/en/a.md"):
            (self.root / f).write_text('---\npkgs: "hono", zod\n---\n', encoding="utf-8")
        viejos = v.ROOT, v.DATA, v.get
        self.addCleanup(lambda: (setattr(v, "ROOT", viejos[0]), setattr(v, "DATA", viejos[1]), setattr(v, "get", viejos[2])))
        v.ROOT, v.DATA, v.get = self.root, self.root / "data", self.get
        self.npm = {"hono": "4.1.0", "zod": "4.1.0"}
        self.sec, self.feed, self.modelos, self.roto = {}, ["Uno"], ["gpt-6"], ""
        v.guardar("fuentes.json", {"fuentes": {"F": {"url": "https://f/feed", "avisa": "Security|SDK \\d+$"}}})
        self.corre()

    def get(self, url, data=None, timeout=20):
        if self.roto and self.roto in url:
            raise OSError("caído")
        if "advisories" in url:
            return json.dumps(self.sec)
        if url.startswith(v.NPM):
            return json.dumps({"version": self.npm[url.split("/")[-2]]})
        if url == "https://f/feed":
            return "".join(f"<item><title><![CDATA[{t}]]></title></item>" for t in self.feed)
        return "".join(f"(/api/docs/models/{m}.md) claude-opus-5-6 <title>Introducing Gemini Helium</title>" for m in self.modelos)

    def corre(self):
        v.main()
        p = self.root / "data/changes.md"
        return p.read_text(encoding="utf-8") if p.exists() else ""

    def test_primera_vez_y_menores_no_avisan(self):
        self.assertEqual(self.corre(), "")
        self.npm["zod"] = "4.2.0"
        self.feed.insert(0, "Un artículo cualquiera")
        self.assertEqual(self.corre(), "")
        self.assertIn("4.1.0 → 4.2.0", (self.root / "data/resumen.md").read_text(encoding="utf-8"))

    def test_mayor_avisa_una_vez_y_cita_la_pagina(self):
        self.npm["hono"] = "5.0.3"
        t = self.corre()
        self.assertIn("4.1.0 → **5.0.3**", t)
        self.assertIn("`content/a.md`", t)
        self.assertEqual(self.corre(), "")

    def test_es_mayor(self):
        for a, b, r in (("8.0.0-rc.45", "8.0.1", True), ("0.45.4", "0.46.0", True), ("0.45.4", "0.45.5", False),
                        ("8.0.0-rc.1", "8.0.0-rc.2", False), ("9.9.9", "10.0.0", True), ("5.1.0", "5.2.0", False)):
            self.assertEqual(v.es_mayor(a, b), r, (a, b))

    def test_seguridad_solo_alta_y_una_vez(self):
        aviso = lambda n, s: {"url": f"https://g/{n}", "title": n, "severity": s, "vulnerable_versions": "<5"}
        self.sec = {"hono": [aviso("leve", "low"), aviso("grave", "critical")]}
        t = self.corre()
        self.assertIn("CRÍTICA", t)
        self.assertNotIn("leve", t)
        self.assertEqual(self.corre(), "")

    def test_modelo_nuevo(self):
        self.modelos.append("gpt-7-astra")
        self.assertIn("`gpt-7-astra`", self.corre())
        self.modelos.pop()
        self.corre()
        self.modelos.append("gpt-7-astra")
        self.assertEqual(self.corre(), "", "un modelo que desaparece y vuelve no es nuevo")

    def test_feed_mira_todas_las_entradas_nuevas(self):
        self.feed = ["Relleno", "December Security Release", "Expo SDK 60", "Expo SDK 60 Beta is out", "Uno"]
        t = self.corre()
        self.assertIn("### 🔴 Seguridad\n- **F**: December Security Release", t)
        self.assertIn("Expo SDK 60", t)
        self.assertNotIn("Beta", t)

    def test_fuente_caida_avisa_a_la_tercera_y_se_recupera(self):
        self.roto = "f/feed"
        self.assertEqual([bool(self.corre()) for _ in range(4)], [False, False, True, False])
        self.roto = ""
        self.assertEqual(self.corre(), "")
        self.assertEqual(v.leer("vigilante.json", {})["fallos"], {})


if __name__ == "__main__":
    unittest.main()
