---
title: Datos estructurados (schema.org)
desc: Datos estructurados con schema.org para describir páginas a buscadores, con tipos habituales, ejemplos JSON-LD y pautas de validación.
---
Los datos estructurados describen la página en un formato que las máquinas leen sin interpretar el texto. Se añaden como **JSON-LD** en el `<head>`.

## Tipos más útiles
| Página | Tipo |
|---|---|
| Artículo / guía | `Article`, `TechArticle` |
| Migas de pan | `BreadcrumbList` |
| Preguntas y respuestas | `FAQPage` (Google dejó de mostrar los resultados enriquecidos de FAQ en mayo de 2026: no lo añadas esperando visibilidad ahí) |
| Organización / sitio | `Organization`, `WebSite` |
| Producto | `Product` + `Offer` + `AggregateRating` |
| Receta, evento, vídeo | `Recipe`, `Event`, `VideoObject` |

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "TechArticle",
  "headline": "Propiedades reactivas en Lit 3",
  "inLanguage": "es",
  "dateModified": "2026-10-29",
  "author": {"@type": "Person", "name": "Tu nombre"}
}
</script>
```

## Reglas
- Marca solo lo que **se ve en la página**. Datos que el usuario no ve pueden causar penalización.
- Una fuente de verdad: genera el JSON-LD desde los mismos datos que la página (como hace este sitio).
- Valida con **Rich Results Test** y el **Schema Markup Validator**.
- Fechas ISO 8601; URLs absolutas.

> [!AI] Cuidado
> La IA inventa propiedades o ratings. No marques valoraciones que no existen: es contra las políticas y arriesgas acción manual.

=== esquema
# Fundamentos
- JSON-LD — formato recomendado, en el head.
- schema.org — vocabulario de tipos.
# Tipos
- Article y TechArticle — guías y artículos.
- BreadcrumbList — migas de pan.
- Organization y WebSite — la entidad y el sitio.
- Product — con Offer y valoraciones reales.
=== test
? ¿Qué marcas con datos estructurados?
* Solo lo que se ve en la página
- Datos ocultos para posicionar mejor
- Valoraciones inventadas
! Marcar lo invisible va contra las políticas.
? ¿Cómo validas el marcado?
- A ojo
* Rich Results Test y Schema Markup Validator
- Con un linter de CSS
! Detectan errores y propiedades no válidas.
? ¿Cuál es el formato recomendado?
* JSON-LD
- Microdatos solo
- XML antiguo
! Es independiente del HTML visible.
