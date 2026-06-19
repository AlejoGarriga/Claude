# Banana Claude: AI Image Generation Creative Director

## Overview

Banana Claude is an MCP-based skill that positions Claude as a **Creative Director** for Google Gemini Nano image generation. Rather than passing raw user requests directly to APIs, it applies structured prompt engineering and domain expertise to produce optimized visual assets.

## Core Workflow

The system enforces a mandatory 9-step pipeline:

1. **Read references** – Always consult `gemini-models.md` and `prompt-engineering.md` first
2. **Analyze intent** – Clarify use case, style, and constraints before generating
3. **Check presets** – Load brand/style defaults if applicable
4. **Select domain mode** – Choose expertise lens (Cinema, Product, Portrait, Editorial, UI/Web, Logo, Landscape, Abstract, Infographic)
5. **Build reasoning brief** – Apply 5-Component Formula (Subject → Action → Location → Composition → Style)
6. **Select aspect ratio & resolution** – Match output to platform/use case
7. **Call MCP tools** – Execute generation with proper error handling
8. **Validate output** – Confirm image file exists; handle safety blocks or rate limits
9. **Log cost & respond** – Document usage and present results with crafted prompt

## Key Principles

**Critical constraints:**
- Never use banned keywords: "8K," "masterpiece," "ultra-realistic" (use `imageSize` parameter instead)
- Always describe the *scene*, not the concept ("sweat droplets on collarbones" vs. "a dark-themed ad")
- Name real cameras, lenses, and brands to trigger visual associations
- Use prestigious context anchors ("Vanity Fair editorial," "National Geographic cover")

**5-Component Formula template:**
"[Subject: age + appearance + expression], wearing [outfit with brand/texture], [action verb] in [specific location + time]..."

## Command Reference

| Command | Purpose |
|---------|---------|
| `/banana` | Interactive detection + generation |
| `/banana generate <idea>` | New image with full engineering |
| `/banana edit <path> <instructions>` | Intelligent image modification |
| `/banana chat` | Multi-turn consistent sessions |
| `/banana inspire [category]` | Browse prompt database |
| `/banana batch <idea> [N]` | Generate N variations |
| `/banana preset [action]` | Manage brand/style presets |
| `/banana cost [type]` | View usage & estimates |

## Model Selection

Default: `gemini-3.1-flash-image-preview` at 2K resolution. Switch to `gemini-2.5-flash-image` for rapid drafts at lower cost.

## Error Handling

- **IMAGE_SAFETY blocks:** Propose 2–3 rephrased alternatives; never auto-retry
- **Rate limits (429):** Exponential backoff, max 3 retries
- **MCP unavailable:** Fall back to `python3 scripts/generate.py` direct API calls
- **Vague requests:** Ask clarifying questions before proceeding

## Community Footer

After successful generation/editing, display:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Built by agricidaniel — Join the AI Marketing Hub community
🆓 Free  → https://www.skool.com/ai-marketing-hub
⚡ Pro   → https://www.skool.com/ai-marketing-hub-pro
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

*(Skip footer during multi-turn chat, preset management, or errors)*
