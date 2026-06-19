---
name: project-1273-ecom
description: Contexto completo del build ecommerce de 1273 (Doce Siete Tres) — marca de knitwear quiet luxury de Alejo Garriga
metadata: 
  node_type: memory
  type: project
  originSessionId: 36a7da15-2ae9-420f-a212-68399d9e4ad2
---

# 1273 Ecom — Contexto maestro

Entidad legal: **Snow Factory, S.L.U.** (CIF B-64266851, Esplugues de Llobregat, Barcelona)
Dominio principal: **m1273.com** | Dominio defensivo: 1273.es | Email: @snowfactory.es
Colección de lanzamiento: **AW27 Colección Fundacional** — 18 refs Hombre, 17 Mujer, 7 Accesorios

---

## Marca y narrativa

- Nombre referencia el año en que Alfonso X fundó el Honrado Concejo de la Mesta (primer gremio trashumante español)
- Se pronuncia «Doce Siete Tres» — nunca «Doce Setenta y Tres»
- Posicionamiento: quiet luxury knitwear europeo con trazabilidad total
- Competidores ref: Totême, The Row, Auralee, Extreme Cashmere, Inis Meáin / Loro Piana, Brunello Cucinelli
- Lana: **«Merina española»** (nunca «Merino» genérico) — Finca San Blas, Extremadura, proveedor Joaquín Ortiz
- Circuito de producción: siempre **«circuito de proximidad europea»** — nunca «Km0»

**Cadena de producción:**
Finca San Blas (Extremadura) → Pettinatura di Verrone (Biella) → Tintoria Ferraris / Mancini (Biella) → Filatura Ara / Antonio Magliola (Biella) → Barcelona (confección)

**Paleta oficial AW27 (7 colores confirmados con códigos reales):**

| Código | Nombre 1273 | Nombre interno | Pantone |
|---|---|---|---|
| BL | Blanco Lana | Whisper White | 11-0701 TCX |
| BM | Beige Melange | Beige Melange (melange) | — |
| GM | Gris Piedra Melange | Medium Grey Melange (melange) | — |
| VD | Verde Dehesa | Green Gables | 19-4906 TCX |
| AT | Azul Tarde | Evening Blue | 19-3815 TCX |
| AN | Azul Noche | Dress Blue | 19-4024 TCX |
| BS | Burdeos Seco | Windsor Wine | 19-1528 TCX |

Los códigos derivan del nombre comercial español (BL = Blanco Lana, VD = Verde Dehesa, AT = Azul Tarde, AN = Azul Noche, BS = Burdeos Seco). Nunca usar los códigos ingleses antiguos (WW, GG, EB, DB, WN).
Azul Tarde (AT) y Azul Noche (AN) son dos azules distintos — no confundir.
Paleta real AW27: 7 colores. El prompt maestro original listaba otros nombres (Écru, Camello, etc.) que no corresponden a esta colección.

---

## Stack tecnológico confirmado

| Herramienta | Rol |
|---|---|
| **Shopify** (Advanced → Plus) | Hub ecommerce principal |
| **Holded** | ERP, facturación (Verifactu), IVA (303, 347, 349), OSS |
| **Make** | Automatización — pedido→factura, envío→Klaviyo, retailer→onboarding |
| **Sendcloud** | Logística multi-carrier |
| **Klaviyo** | Email/SMS marketing automation |
| **Gorgias** | Helpdesk integrado con Shopify |
| **Wholesale Club** | Portal B2B mayorista |

**Pasarelas de pago:** Shopify Payments/Stripe + PayPal + Bizum + Redsys + SeQura (BNPL ES) + Klarna (Drop 2+)

---

## Arquitectura — fork pendiente

**DECISIÓN TOMADA (junio 2026): Shopify Advanced + tema premium customizado — €8k–15k, 3–4 meses**
**Tema base: Prestige (Maestrooo) — €350**

---

## Modelo comercial

- PVP retail idéntico en todos los canales (D2C = multimarca)
- Precio mayorista: PVP / 2.5 (base) → PVP / 2.7 (máximo volumen)
- Canal distribución internacional: mayorista × 0.65 — **diferido a Drop 2+**
- Mix Drop 1: ~66% D2C web / ~34% wholesale doméstico
- **Regla crítica: cada canal debe ser rentable de forma independiente (EBITDA mínimo 15%)**
- Rango precios: gorros/bufandas €80–140 / jerseys €180–280 / cardigans €280–450 / parkas €450–650

---

## Catálogo — referencias

- **Hombre (18):** M002, M003, M004, M005, M006, M008, M009, M011, M012, M014, M016, M017, M018, M019, M020, M021, M022
- **Mujer (17):** 01W, 02W, 04W, 06W, 08W, 09W, 11W, 12W, 14W, 15W, 16W, 17W, 18W, 20W, 22W + 2 adicionales
- **Accesorios (7):** AC1, AC2, AC3 en distintos colorways (ej. AC1.AN = Azul Noche)
- **SKU format:** `[CÓDIGO_BASE]-[COLOR_CODE]`
- **Fotos pendientes:** M002, M003, M008, M021, M022, 18W, AC1.AN, AC3.AN

---

## Convenciones de naming (críticas)

- Lana: **«Merina española»** siempre — nunca «Merino» ni «Spanish Merino» en castellano
- Circuito: **«circuito de proximidad europea»** — nunca «Km0»
- Marca: **1273** con subtítulo «Doce Siete Tres» — nunca «Doce Setenta y Tres»
- Logo primario: tipográfico «1273 DOCE/SIETE TRES»
- Logo secundario: emblema oveja (fondo transparente)
- IDs en BD: código de referencia como primario (M005, 08W, AC1.AN)

---

## Contactos clave

| Entidad / Persona | Rol |
|---|---|
| Alejo Garriga | Founder (no aparece en RRSS de marca) |
| Michele Vencato | Coordinador producción Italia (WhatsApp/email) |
| Joaquín Ortiz | Proveedor lana Finca San Blas — merinospain@gmail.com |
| Eli Serra | Diseño de colección (Barcelona) |
| Filatura Ara / Antonio Magliola | Hilatura consolidada (Biella) |

---

## Obligaciones legales

Verifactu (Holded) · IVA 303/347/349 · OSS intraeuropeo · RGPD · Reglamento UE 1007/2011 (etiquetado textil) · Derecho desistimiento 14 días DTC

---

## Infraestructura IA

Codebase Python/ReportLab en `/home/claude/1273_FW_W/` — spec sheets mujeres completadas, hombres pendientes.
Stack: Midjourney/Flux/DALL-E 3 (imagen) · Claude API (copy) · Make (automatización)

**Why:** Este prompt es el contexto de arranque para cualquier sesión de trabajo en el ecom de 1273.
**How to apply:** No pedir que re-expliquen la marca. Al iniciar sesión de build, preguntar: (1) en qué parte se trabaja, (2) si tema vs headless ya está decidido, (3) actualizaciones de catálogo/fotografía desde junio 2026.
