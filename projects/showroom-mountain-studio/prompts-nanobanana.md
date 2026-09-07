# Prompts para Nano Banana · Showroom The Mountain Studio

Versión 2 · operativa de showroom: doble barra de colgar, sin estanterías de muro.

## Por qué la versión 1 no daba la misma sala

Los tres prompts describían la habitación con palabras distintas. Gemini no tiene
memoria entre llamadas: cada variación de redacción le hace reconstruir otra sala.
La corrección es estructural, no literaria:

1. **Bloque fijo idéntico** en los tres prompts, copiado carácter a carácter.
2. **Sólo cambia la última frase**, la de cámara.
3. **Siempre con imagen de entrada**, nunca generación de cero: la vista 1 parte de
   la imagen cálida ya aprobada; las vistas 2 y 3 parten del resultado de la vista 1.

## Cambio de operativa respecto a la versión 1

| | Antes | Ahora |
|---|---|---|
| Colgado | Una barra a +1,60 · 42 prendas | **Doble barra a +1,05 y +2,00 · ~140 prendas** |
| Baldas de muro | 5 tramos con 18 pilas | **Una balda alta de cajas sobre la barra superior** |
| Doblado | Repartido entre muros y mesa | **Sólo la mesa central** |
| Muro de ventanas | Baldas + telesilla | **Telesilla y rótulo, nada más** |
| Presupuesto | 12.170 € | **≈ 11.600 €** (−570 € de baldas de roble) |

---

## BLOQUE FIJO — idéntico en los tres, no tocar una coma

```
The same wholesale showroom throughout: a small room 7.5 by 5.5 metres with a 2.7
metre suspended white acoustic ceiling and slim black track lighting. One single
wall, on the long right side, is clad floor to ceiling in vertical natural oak slats
20 by 40 mm with 6 mm shadow gaps; the other three walls are bare matte warm-white
plaster with an 8 cm matte black skirting. That oak wall carries matte black steel
slotted uprights every 1.1 m and two levels of black hanging rails, the upper rail
at 2.0 m and the lower at 1.05 m, both filled with ski jackets and shells in black,
sand and grey on identical black hangers, about fourteen garments per metre with air
between them, and one narrow oak shelf above the upper rail holding plain storage
boxes. On the far wall a horizontal band of three windows with raw linen roller
blinds lowered halfway shows snow-covered mountains, and below the left window a
detached two-seat ski lift chair with a curved steel hanger arm above its slatted
back stands as a bench; the rest of that wall is empty plaster. On the pier to the
right of the windows the wall text "THE MOUNTAIN STUDIO" appears once, in three
stacked lines of matte black condensed sans-serif. In the centre of the room a 2.4
by 0.9 m table of pale oak on a black steel frame carries a few low stacks of folded
knitwear, and it is the only folded product in the room. Light grey oak laminate
floor, one continuous material, no rug. Every artificial light source is warm 3000 K
and leaves soft pools on the oak wall and the floor; the room is empty of people,
calm and uncluttered.
```

## Prompt 1 · vista general

Bloque fijo + esta frase:

```
Seen straight down the centre line of the room from the doorway, shot on a Canon EOS
R5 with a 24 mm tilt-shift lens at f/5.6, eye level 1.55 m, one-point perspective,
vertical lines kept straight, tack-sharp throughout. Architectural Digest interior
feature.
```

**Entrada:** la imagen cálida ya aprobada (la de la pared de roble con las chaquetas).

## Prompt 2 · muro de colección

Bloque fijo + esta frase:

```
Seen at three quarters from the left corner of the room so the oak wall with its two
levels of hanging rails fills most of the frame, shot on a Sony A7R V with a 28 mm
lens at f/5.6, eye level 1.55 m, tack-sharp throughout. Architectural Digest interior
feature.
```

**Entrada:** el resultado del prompt 1.

## Prompt 3 · telesilla a contraluz

Bloque fijo + esta frase:

```
Seen from in front of the oak wall looking back towards the windows, with the ski
lift chair in the foreground rim-lit by the daylight behind it and the oak wall
running out of frame on the right, shot on a Leica SL3 with a 35 mm lens at f/4, eye
level 1.4 m. Architectural Digest interior feature.
```

**Entrada:** el resultado del prompt 1, no el del 2.

---

## Correcciones semánticas si algo se desvía

Gemini no admite prompt negativo. Añadir al final del bloque fijo:

| Sale… | Añadir |
|---|---|
| Madera en más de un muro | `only the right-hand long wall is oak, every other wall is flat warm-white plaster` |
| Rótulo repetido | `the wordmark appears exactly once in the whole room` |
| Estanterías de tienda | `no wall shelving apart from the single box shelf above the upper rail` |
| Percha reventada | `the rails are half full, with a hand's width between garments` |
| Luz fría | `no cool white ceiling panels, every source is warm 3000 K` |
| Sala demasiado grande | `a compact room, the far wall is only 7.5 m away` |
| Banco de parque | `a detached ski lift chair with its curved steel hanger arm, not a park bench` |

## Configuración

| Ajuste | Valor |
|---|---|
| `set_model` | `gemini-3.1-flash-image-preview` |
| `set_aspect_ratio` | `16:9` |
| Entrada | `gemini_edit_image` siempre, nunca `gemini_generate_image` |
| Instrucción de anclaje | Añadir al final: `keep the same room, materials and light as the input image` |
