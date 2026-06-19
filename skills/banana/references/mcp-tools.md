# MCP Tools Reference -- @ycse/nanobanana-mcp

> Package: `@ycse/nanobanana-mcp`

## Tools

### gemini_generate_image
Generate an image from a text prompt.

**Parameters:**
- `prompt` (string, required) -- Text description of the image to generate

**Returns:** Image data + file path (saved to `~/Documents/nanobanana_generated/`)

### gemini_edit_image
Edit an existing image with text instructions.

**Parameters:**
- `imagePath` (string, required) -- Path to the image file to edit
- `prompt` (string, required) -- Edit instructions

### gemini_chat
Multi-turn visual conversation maintaining session context.

**Parameters:**
- `message` (string, required) -- Chat message (can reference previous images)

### set_aspect_ratio
Configure the aspect ratio for subsequent image generations.

**Parameters:**
- `ratio` (string, required) -- e.g., "16:9", "1:1", "9:16"

**Supported:** 1:1, 16:9, 9:16, 4:3, 3:4, 2:3, 3:2, 4:5, 5:4, 1:4, 4:1, 1:8, 8:1, 21:9

### set_model
Switch the active Gemini model.

**Parameters:**
- `model` (string, required) -- Model identifier

**Available:**
- `gemini-3.1-flash-image-preview` (default -- Nano Banana 2)
- `gemini-2.5-flash-image` (stable fallback)

### get_image_history
Retrieve list of images generated in the current session. No parameters.

### clear_conversation
Reset session context and conversation history. No parameters.

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GOOGLE_AI_API_KEY` | Yes | API key from https://aistudio.google.com/apikey |
| `NANOBANANA_MODEL` | No | Override default model |

## Output Directory
All generated images saved to: `~/Documents/nanobanana_generated/`

## Error Response Taxonomy

| Error | Cause | Response |
|---|---|---|
| HTTP 429 | Rate limit | Exponential backoff, max 3 retries |
| HTTP 400 FAILED_PRECONDITION | Billing not enabled | User must enable billing |
| `finishReason: "IMAGE_SAFETY"` | Content policy block | Rephrase prompt, propose 2-3 alternatives |
| Empty `parts` in response | Wrong responseModalities | Must include "IMAGE" |

## ❌ Parameters That Do NOT Exist for Gemini Image Models

- `numberOfImages` / `n` / `sampleCount` -- Gemini generates ONE image per call
- `negativePrompt` -- use semantic reframing instead
- `seed` -- not supported
