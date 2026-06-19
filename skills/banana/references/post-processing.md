# Post-Processing Pipeline Reference

> Load this on-demand when the user needs image manipulation after generation.

## Prerequisites

```bash
which magick    # ImageMagick 7 (preferred)
which convert   # ImageMagick 6 (fallback)
which ffmpeg    # For video/animation
```

## Common Operations

### Resize for Platforms

```bash
# Instagram post (1080x1080)
magick input.png -resize 1080x1080^ -gravity center -extent 1080x1080 instagram.png

# YouTube thumbnail (1280x720)
magick input.png -resize 1280x720^ -gravity center -extent 1280x720 youtube-thumb.png

# Twitter/X header (1500x500)
magick input.png -resize 1500x500^ -gravity center -extent 1500x500 twitter-header.png
```

### Background Removal (Transparency)

```bash
# Remove solid white background
magick input.png -fuzz 10% -transparent white output.png

# Auto-crop transparent padding
magick input.png -trim +repage output.png
```

### Format Conversion

```bash
# PNG to WebP
magick input.png -quality 85 output.webp

# PNG to JPEG
magick input.png -background white -flatten -quality 90 output.jpg
```

## Green Screen Transparency Pipeline

Gemini cannot generate transparent backgrounds. Workaround:

### 1. Append to any prompt:
```
on a solid bright green (#00FF00) chroma key background
with a thin white outline separating the subject from the background
```

### 2. Remove green screen:
```bash
magick input.png -fuzz 20% -transparent "#00FF00" output.png
```

### 3. Clean edges:
```bash
magick output.png -channel A -blur 0x1 -level 50%,100% -trim +repage final.png
```

## Animation

```bash
# Create GIF from multiple images
magick -delay 100 frame1.png frame2.png frame3.png animation.gif

# Create MP4 from image sequence
ffmpeg -framerate 1 -pattern_type glob -i '*.png' -c:v libx264 -pix_fmt yuv420p slideshow.mp4
```
