# Prompts para Nano Banana · Showroom The Mountain Studio (escenario B)

Escritos según las reglas del skill `skills/banana`: párrafo narrativo (nunca lista
de keywords), sin palabras prohibidas (`photorealistic`, `8K`, `masterpiece`,
`hyperrealistic`, `highly detailed`…), anclaje editorial en vez de adjetivos de
calidad, y texto de rótulo por debajo de 25 caracteres con ubicación explícita.

## Configuración previa

| Ajuste | Valor |
|---|---|
| `set_model` | `gemini-3.1-flash-image-preview` (Nano Banana 2) |
| `set_aspect_ratio` | `16:9` para las tres vistas |
| Imágenes por llamada | 1 — Gemini no acepta `n`, `seed` ni `negativePrompt` |

Para que las tres vistas parezcan la misma sala, encadénalas con `gemini_chat`
(«same room as the previous image, now seen from…») en lugar de tres
`gemini_generate_image` independientes.

**Atajo recomendado:** pasar `ref-vistaA.png`, `ref-vistaB.png` y `ref-vistaC.png`
a `gemini_edit_image` con el prompt correspondiente y la instrucción
«keep the exact layout, proportions and camera angle of this drawing».
Así la foto sale de esta sala, no de una sala genérica.

---

## 1 · Vista general desde el acceso

A compact 41 m2 wholesale showroom for a Scandinavian ski and mountain apparel
label, seen straight down its centre line from the doorway. The right-hand wall is
clad floor to ceiling in vertical natural oak slats, 20 mm thick with 6 mm shadow
gaps, carrying matte black steel slotted uprights, a single hanging rail at 1.6 m
with black, sand and grey technical jackets spaced a hand's width apart, and three
oak shelves of neatly folded knitwear. The opposite wall is bare matte warm-white
plaster with one large black-and-white alpine photograph. Ahead, a horizontal band
of three windows with raw linen roller blinds lowered halfway shows snow-covered
peaks; below the left window sits a salvaged steel chairlift bench with a slatted
seat, and to the right of the windows the wall text "THE MOUNTAIN STUDIO" is set in
three stacked lines of matte black condensed sans-serif. In the centre a 2.4 by
0.9 m table of pale oak on a black steel frame holds four low stacks of folded
garments. Light grey oak laminate floor, 8 cm matte black skirting, white suspended
acoustic ceiling with black track spots. Warm 3000 K accent light pools on the oak
wall and floor while cool daylight enters from the windows; the room is empty of
people, calm and uncluttered. Shot on a Canon EOS R5 with a 24 mm tilt-shift lens at
f/5.6, eye level 1.55 m, one-point perspective, vertical lines kept straight,
tack-sharp throughout. Architectural Digest interior feature.

## 2 · Muro de colección en roble

The oak feature wall of a small Scandinavian ski apparel showroom, seen at three
quarters from the left corner of the room. Five and a half metres of vertical
natural oak slats, 20 mm thick with 6 mm shadow gaps, run floor to ceiling, warm
honey grain catching the light. Six matte black steel slotted uprights divide the
wall every 1.1 m; on the left half a single black rail at 1.6 m carries about thirty
technical ski jackets in black, sand and grey on matching black hangers, evenly
spaced with air between them; on the right half three oak shelves at 1.0, 1.5 and
2.0 m hold low stacks of folded merino knitwear. Along the top of the wall the text
"THE MOUNTAIN STUDIO" runs in small matte black condensed sans-serif letters. A
black track of narrow-beam spots grazes the wall from above, laying soft warm 3000 K
pools over the slats and spilling onto a light grey oak laminate floor that returns
a faint reflection. In the foreground the corner of a pale oak and black steel
presentation table crosses the frame with two folded garments on it. Matte
warm-white walls elsewhere, 8 cm black skirting, white acoustic ceiling. The room is
empty of people, quiet and precise. Shot on a Sony A7R V with a 28 mm lens at f/5.6,
eye level 1.55 m, tack-sharp throughout. Architectural Digest interior feature.

## 3 · La telesilla a contraluz

A salvaged two-seat steel chairlift bench, weathered dark grey with a slatted back
and a vertical hanger arm, standing against the window wall of a small Scandinavian
ski apparel showroom as a seat for visiting buyers. Behind it a horizontal band of
three windows with raw linen roller blinds lowered halfway lets a cool wash of
mountain daylight into the room, snow-covered peaks visible through the glass. To
the right of the windows a run of two oak shelves on matte black steel uprights
carries folded technical knitwear in sand and grey, and further right the wall text
"THE MOUNTAIN STUDIO" is set in three stacked lines of matte black condensed
sans-serif on bare warm-white plaster. In the foreground the corner of a pale oak
and black steel table enters the frame, slightly out of focus. Light grey oak
laminate floor, 8 cm black skirting, white suspended acoustic ceiling with black
track spots adding warm 3000 K light that balances the cool daylight from behind.
The bench is rim-lit by the windows, its steel frame reading as a dark silhouette
against the bright blinds. The room is empty of people, calm and uncluttered. Shot
on a Leica SL3 with a 35 mm lens at f/4, eye level 1.4 m, tack-sharp on the
chairlift bench. Architectural Digest interior feature.

---

## Ajustes finos por si la primera tirada falla

| Si sale… | Añade al prompt |
|---|---|
| Demasiada madera, tipo cabaña | «only one wall is oak, the other three walls are bare matte warm-white plaster» |
| Rack demasiado lleno | «only twelve to fifteen garments per linear metre, generous empty space between them» |
| Luz de oficina fría | «no cool white ceiling light, every artificial source is warm 3000 K» |
| Suelo con brillo de espejo | «matte laminate floor with a faint diffuse reflection, not glossy» |
| Rótulo mal escrito | Repetir con `gemini_edit_image` y sólo «replace the wall text with THE MOUNTAIN STUDIO in three stacked lines» |
| Gente en la escena | «the showroom is closed and deserted, no people, no mannequins» |

Nota: Gemini no tiene parámetro de prompt negativo. Lo de arriba es reformulación
semántica, que es como el propio skill indica resolverlo.
