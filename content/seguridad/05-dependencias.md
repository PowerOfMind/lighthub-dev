---
title: Dependencias y slopsquatting
desc: Dependencias y slopsquatting para detectar paquetes inventados o maliciosos, con comprobaciones previas a la instalación y medidas de seguridad.
---
## Slopsquatting
Los modelos a veces **recomiendan paquetes que no existen**. Un atacante registra ese nombre con código malicioso; quien copia el `npm install` sin mirar lo instala. También pasa con typosquatting (`reqeusts`).

## Antes de instalar
```bash
npm view <paquete>            # ¿existe? ¿quién lo mantiene? ¿cuándo se publicó?
npm view <paquete> time.created repository.url dist.unpackedSize
```
Señales de alarma: creado hace días, pocas descargas, sin repositorio, nombre casi igual a uno famoso, scripts `postinstall` que descargan cosas.

## Reducir riesgo
- **Menos dependencias**: si son 10 líneas, escríbelas.
- Commitea el lockfile; `npm ci` en CI.
- `npm audit` (o `osv-scanner`) y Dependabot/Renovate con revisión.
- **npm 12** bloquea por defecto los scripts de instalación de las dependencias: revisa y aprueba solo los necesarios con `npm install-scripts approve`. Con npm 11 o anterior, usa `npm install --ignore-scripts` para paquetes nuevos.
- Fija versiones críticas; evita `latest` y rangos amplios en producción.
- Para CDN: usa `integrity` (SRI) y versión exacta.
- Activa 2FA en tu cuenta de npm/GitHub; publica con *provenance*.

## Agentes y herramientas
Los agentes también instalan paquetes y ejecutan scripts. Configura que **pidan confirmación** para `npm install`, `curl | sh` y cualquier comando destructivo.

> [!AI] Pregunta útil
> "¿Hay una forma sin dependencia nueva? Si no, dame 3 candidatas con enlace al repositorio y fecha de último release." Y compruébalas tú.

=== esquema
# Amenaza
- Slopsquatting — la IA recomienda un paquete inexistente y alguien lo registra.
- Typosquatting — nombre casi igual a uno famoso.
# Defensa
- npm view — existe, creado cuándo, repositorio.
- Menos dependencias — si son 10 líneas, escríbelas.
- Scripts de instalación — bloqueados por defecto en npm 12; antes, --ignore-scripts.
=== test
? ¿Qué es el slopsquatting?
* Registrar un paquete malicioso con un nombre que la IA suele inventar
- Un tipo de CSS
- Comprimir paquetes
! Quien copia el npm install sin mirar lo instala.
? Señal de alarma al evaluar un paquete:
- Tiene README
* Creado hace días, sin repositorio y con scripts postinstall
- Usa TypeScript
! Estas señales combinadas indican riesgo.
? ¿Cómo reduces superficie de ataque?
* Menos dependencias y versiones fijadas con lockfile
- Usar latest en producción
- Instalar todo global
! Cada dependencia es código que ejecutas.
