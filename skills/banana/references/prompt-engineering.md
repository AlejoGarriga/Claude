# Prompt Engineering Reference -- Banana Claude

> Load this on-demand when constructing complex prompts or when the user
> asks about prompt techniques.
> Aligned with Google's March 2026 "Ultimate Prompting Guide" for Gemini image generation.

## The 5-Component Prompt Formula

Write as natural narrative paragraphs -- NEVER as comma-separated keyword lists.

### Component 1 -- SUBJECT
Who or what is the primary focus. Be specific about physical characteristics, material, species, age, expression.

**Good:** "A weathered Japanese ceramicist in his 70s, deep sun-etched wrinkles, calloused hands cradling a freshly thrown tea bowl"
**Bad:** "old man, ceramic, bowl"

### Component 2 -- ACTION
What the subject is doing. Use strong present-tense verbs.

**Good:** "leaning forward with intense concentration, gently smoothing the rim with a wet thumb"
**Bad:** "making pottery"

### Component 3 -- LOCATION / CONTEXT
Where the scene takes place with environmental details, time of day, atmosphere.

**Good:** "inside a traditional wood-fired anagama kiln workshop, late afternoon light filtering through rice paper screens"
**Bad:** "workshop, afternoon"

### Component 4 -- COMPOSITION
Camera perspective, framing, and spatial relationship.

**Good:** "intimate close-up shot from slightly below eye level, shallow depth of field"
**Bad:** "close up"

### Component 5 -- STYLE (includes lighting)
Visual register, aesthetic, medium, and lighting. Reference real cameras, film stock, photographers, publications.

**Good:** "shot on a Fujifilm X-T4 with warm color science, warm directional light creating gentle Rembrandt lighting. Reminiscent of Dorothea Lange's documentary portraiture"
**Bad:** "photorealistic, 8K, masterpiece"

## ❌ BANNED PROMPT KEYWORDS -- NEVER USE THESE

- "4k" / "8k" / "ultra HD" / "high resolution"
- "masterpiece"
- "highly detailed" / "ultra detailed"
- "trending on artstation"
- "hyperrealistic" / "ultra realistic"
- "photorealistic"
- "best quality"
- "award winning"

## USE THESE INSTEAD (prestigious context anchors):
- "Pulitzer Prize-winning cover photograph"
- "Vanity Fair editorial portrait"
- "National Geographic cover story"
- "WIRED magazine feature spread"
- "Architectural Digest interior"
- "Magnum Photos documentary"

## ⚠️ NEGATIVE PROMPTS -- No API parameter exists

Gemini has NO negative prompt parameter. Use semantic reframing:
- Instead of "no blur" → "sharp, in-focus, tack-sharp detail"
- Instead of "no people" → "empty, deserted, uninhabited"
- Instead of "no text" → "clean, uncluttered, text-free"

## Prompt Length Guide

| Use case | Target length |
|---|---|
| Quick draft | 20–60 words |
| Standard generation | 100–200 words |
| Complex professional | 200–300 words |

## Text Rendering Tips
- Quote exact text: `with the text "OPEN DAILY" in bold condensed sans-serif`
- **25 characters or less** -- practical limit for reliable rendering
- **2-3 distinct phrases max**
- Specify placement: "centered at the top third"

## Proven Prompt Templates

### Instagram Ad
```
Hyper-realistic gym selfie of athletic 24yo influencer with glowing olive skin,
wearing crinkle-textured athleisure set in mauve. iPhone 16 Pro Max front-facing
portrait mode capturing sweat droplets on collarbones. Vanity Fair wellness editorial aesthetic.
```

### Product / Commercial
```
Gatorade bottle with condensation dripping down the sides, surrounded by lightning
bolts and a burst of vibrant blue and orange light rays. Commercial food photography
for an advertising campaign. Bon Appetit magazine cover aesthetic.
```

### Fashion / Editorial
```
A 24-year-old female AI influencer posing confidently in an urban cityscape during
golden hour. Captured with Sony A7R IV at 85mm f/1.4, shallow depth of field with warm golden bokeh.
```

### SaaS / Tech Marketing
```
A floating glassmorphism UI card on a deep charcoal background showing a content
analytics dashboard. Subtle grid lines, frosted glass effect with 20% opacity, teal glow.
Clean premium SaaS aesthetic.
```

## Safety Filter Rephrase Strategies

| Category | Rephrase approach |
|----------|-------------------|
| Violence/weapons | Use metaphor or aftermath: "battle-worn" → "weathered veteran" |
| Real public figures | Use archetypes: "tech entrepreneur in a minimalist office" |
| NSFW/suggestive | "fashion editorial, fully clothed, editorial pose" |

## Common Prompt Mistakes

1. Keyword stuffing -- stacking generic quality terms
2. Tag lists -- Gemini wants prose
3. Missing lighting
4. No composition direction
5. Vague style
6. Ignoring aspect ratio
7. Text longer than ~25 characters
