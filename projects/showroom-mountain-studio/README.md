# Showroom Esplugues · Conversión Picture → The Mountain Studio

Propuesta de rediseño del showroom B2B a partir de cuatro fotografías del estado actual.

- `showroom-tms.html` — dossier completo (publicado como artifact).

## Resumen

| Escenario | Inversión | €/m² | Plazo |
|---|---|---|---|
| A · Esencial | 4.970 € | 121 | 6 días |
| B · Recomendado | 12.170 € | 297 | 14 días |
| C · Integral | 20.770 € | 507 | 24 días |

Material existente reutilizado: 6.450 € de reposición evitados (cremallera, suelo, mobiliario, falso techo, carril).

## Supuestos abiertos

- Superficie 41 m² estimada desde la retícula de falso techo — pendiente de medición.
- El código de retail de TMS se deriva de su posicionamiento (Zermatt, fundadores de Peak Performance, tienda de fábrica en Åre); la web de la marca está bloqueada por la política de red de la sesión. Validar tono de madera y tipografía del corpóreo contra su manual de retail antes de encargar material.
- Margen bruto del 30 % en la tabla de retorno: supuesto de trabajo, no dato de Snow Factory.

## Vistas del escenario B

- `showroom-tms-render.html` — vistas a escala, antes/después, alzados acotados y ficha de montaje (publicado como artifact).
- `render.py` — genera las tres perspectivas y los dos alzados por proyección geométrica de la sala (7,5 × 5,5 × 2,7 m). Ejecutar: `python3 render.py`.

Cotas de montaje: barra +1,60 · baldas Z2 +1,00 / +1,48 / +1,96 · baldas Z3 +0,56 / +0,90 (tramo de 1,90 m) · densidad 14 prendas/ml (≈132 expuestas) · lama de roble 20 × 40 mm con junta de 6 mm · zócalo 8 cm.

La silla de telesilla se conserva y se sitúa bajo la ventana izquierda (1,35 × 0,42 m, asiento a +0,44). El traslado desplaza el tramo de baldas de Z3 al lado derecho: cuesta cuatro pilas de producto (≈20 prendas) y ahorra el banco de espera del escenario integral.

Las perspectivas llevan tratamiento de render —veta por lama, luz volumétrica a 3000 K, sombras de contacto, reflejo del suelo, viñeta y grano— pero son proyección geométrica, no imagen fotográfica: esta sesión no tiene ningún generador de imagen conectado. El brief para obtener el render fotorrealista en un generador externo está en la sección 07 de la página.

## Render fotográfico

- `prompts-nanobanana.md` — los tres prompts (uno por vista) escritos con las reglas de `skills/banana`, más la tabla de correcciones semánticas.
- `preset-tms-showroom.json` — preset de marca para `~/.banana/presets/`, mantiene materiales, luz y encuadre entre tiradas.
- `ref-vistaA.png`, `ref-vistaB.png`, `ref-vistaC.png` — las vistas exportadas a 2400 px para pasarlas a `gemini_edit_image` como referencia de estructura.

El camino que da mejor resultado es `gemini_edit_image` con el PNG de referencia y el prompt de la vista, añadiendo «keep the exact layout, proportions and camera angle of this drawing».
