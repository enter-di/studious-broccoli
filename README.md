# Realism Formula

A prompt library and CLI tool for generating hyper-realistic AI images of human skin / body parts.

**Full pipeline:** InVideo → Agents & Models → nano-banana-2 → Magnific AI → TakeOne Pro → Kling 2.6

---

## Repository Structure

```
realism-formula/
├── README.md
├── prompts/
│   ├── master_template.json   # Reusable template with [BODY_PART], [SKIN_TONE], [IMPERFECTION] placeholders
│   ├── ear.json
│   ├── forehead.json
│   ├── lips.json
│   ├── eye.json
│   ├── neck_tattoo.json
│   └── bandaid.json
├── generate_prompt.py         # Interactive CLI — builds ready-to-paste JSON prompts
├── requirements.txt
└── .gitignore
```

---

## Full Workflow

### Step 1 — InVideo AI
Generate a source video or rough reference image. Export at the highest available quality.

### Step 2 — Agents & Models
Use AI agents or model pipelines to refine, composite, or prepare the reference before image generation.

### Step 3 — nano-banana-2 (Image Generation)
Use a prompt from `prompts/` (or generate one with the CLI) as input to **nano-banana-2**.

Core prompt principles used across all presets:
- **Extreme macro** framing — skin fills 85% of the frame
- **Medium format film** language — forces optical realism over digital sharpness
- **Raking side-top light at 45°** — makes every pore cast its own micro-shadow
- **Explicit micro-detail list** — pore depth, vellus fuzz, sebum sheen, subsurface color, micro-wrinkles
- **Film grain + lifted blacks** — shadow detail preserved inside pores
- Always use the **negative prompt** to block airbrushed, smooth, or plastic-looking output

### Step 4 — Magnific AI (Upscaling)

Upload the nano-banana-2 output with these exact settings:

| Setting | Value |
|---|---|
| Preset | Low |
| Scale | 2x |
| Creativity | -3 |
| HDR | 0 |
| Resemblance | 3 |
| Fractality | 0 |
| Upscale prompt | `Add micro pores, micro hairs and sharp skin texture.` |

> Keep **Resemblance at 3** and **Creativity at -3** — this preserves the original image while sharpening physical micro-detail without hallucinating new features.

### Step 5 — TakeOne Pro (Optional)
Color grade, retouch, or composite the upscaled still as needed before animation.

### Step 6 — Kling 2.6 (Animation)
Import the Magnific-upscaled image into **Kling 2.6** for subtle, lifelike motion. Keep movements micro-scale — they read as more real than large gestures.

Suggested motion prompts per body part:
- **Ear** — fabric brushing across ear, gentle touch
- **Forehead** — bead of sweat forming, slow muscle tension
- **Lips** — subtle breathing exhale, slight parting
- **Eye** — slow blink, micro eye movement
- **Neck tattoo** — slow neck turn, pulse visible under skin
- **Bandaid** — slow bandaid peel, application press

---

## Prompt Files

### `prompts/master_template.json`
Contains three substitution placeholders:
- `[BODY_PART]` — anatomical region (e.g. ear, cheek, forehead, knuckles, neck, collarbone)
- `[SKIN_TONE]` — descriptive tone (e.g. deep brown-black, warm medium brown, pale with pink undertones)
- `[IMPERFECTION]` — specific physical detail (e.g. raised mole 4mm, healed scar 15mm, freckle cluster, none)

### Body Part Presets

Each preset JSON contains:
- `model` — `nano-banana-2`
- `resolution` — `4K`
- `subject` — `body_part`, `skin_tone`, `imperfections[]`
- `prompt` — full optimized prompt string
- `negative_prompt` — exclusion list
- `upscale` — Magnific AI settings (tool, preset, scale, creativity, hdr, resemblance, fractality, upscale_prompt)

| File | Subject | Skin Tone |
|---|---|---|
| `ear.json` | Right ear with diamond stud | Warm medium brown |
| `forehead.json` | Forehead hairline to brows | Warm medium brown |
| `lips.json` | Lips and chin | Pale beige / pink undertones |
| `eye.json` | Single eye close-up | Deep brown-black / olive-green cast |
| `neck_tattoo.json` | Neck with "PUKE" tattoo | Deep brown-black |
| `bandaid.json` | Pinky finger with fabric bandaid | Deep brown-black |

---

## CLI Usage

```bash
python generate_prompt.py
```

The CLI will:
1. Show available presets (ear, forehead, lips, eye, neck_tattoo, bandaid) plus a **custom** option
2. For **presets** — load the preset JSON and let you override body_part, skin_tone, or imperfections (press Enter to keep defaults)
3. For **custom** — load `master_template.json`, prompt you for body_part, skin_tone, and imperfections, and substitute the placeholders
4. Print the final ready-to-paste JSON prompt
5. Optionally save it to a `.json` file

No pip dependencies — standard library only.

---

## Tips

1. **Raking light** is the single most important realism lever — don't remove it from prompts
2. **"Uncomfortably real — a dermatological study shot by a cinematographer"** — keep this closing line in every prompt
3. **Magnific Resemblance = 3** — critical; prevents the upscaler from drifting from the source image
4. **Kling motion duration** — 3–5 seconds of micro-motion outperforms 10 seconds of obvious movement
5. **Imperfections list** — the more specific the physical descriptor (size, shape, location), the more accurate the render

---

## License

MIT
