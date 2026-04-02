# Realism Formula

A prompt toolkit for generating hyper-realistic AI images of human body parts using **nano-banana-2**, upscaled with **Magnific AI**, and animated with **Kling 2.6**.

---

## Repository Structure

```
realism-formula/
├── README.md
├── prompts/
│   ├── master_template.json   # Template with placeholder fields
│   ├── ear.json
│   ├── forehead.json
│   ├── lips.json
│   ├── eye.json
│   ├── neck_tattoo.json
│   └── bandaid.json
├── generate_prompt.py         # Interactive CLI prompt builder
├── requirements.txt
└── .gitignore
```

---

## Full Workflow

### Step 1 — InVideo AI (Optional base video/image)
Use InVideo AI to generate a base video or rough image as a visual reference or starting point. Export at highest quality available.

### Step 2 — nano-banana-2 (Hyper-realistic still)
Use the JSON prompts in `prompts/` (or generate a custom one) as your input to nano-banana-2.

Key prompt principles:
- Always specify **4K ultra-detailed**
- Include camera specs (Canon EOS R5, 100mm macro)
- List specific skin imperfections for realism (pores, fine lines, hairs)
- Use the provided **negative prompts** to avoid plastic/AI-looking skin

### Step 3 — Magnific AI (4x Upscale)
Upload the nano-banana-2 output to Magnific AI with these settings:

| Setting | Value |
|---|---|
| Scale | 4x |
| Mode | Photo |
| Creativity | 0.3 |
| HDR | 0.5 |
| Resemblance | 0.9 |
| Fractality | 0.5 |

> Tip: Keep **Resemblance** high (0.85–0.95) to preserve the original image. Raise **Creativity** slightly (0.35–0.45) for skin texture enhancement.

### Step 4 — Kling 2.6 (Animation)
Import your Magnific-upscaled image into **Kling 2.6** for subtle, lifelike animation. Recommended motion prompts:

- **Ear**: gentle touch, fabric brushing across ear
- **Forehead**: bead of sweat forming, serum being applied
- **Lips**: subtle breathing, slight parting, product application
- **Eye**: slow blink, eye movement, tear forming
- **Neck tattoo**: slow neck turn, pulse visible under skin
- **Bandaid**: slow bandaid peel, application motion

---

## Quick Start — Prompt Generator

```bash
python generate_prompt.py
```

The interactive CLI will ask you:
1. **Body part** — ear, forehead, lips, eye, neck tattoo, bandaid, or custom
2. **Skin tone** — fair, light, medium, olive, tan, dark, deep
3. **Imperfection / skin detail** — pores, wrinkles, freckles, stubble, etc.

It outputs a ready-to-use JSON prompt and optionally saves it to a file.

---

## Prompt Files

### master_template.json
Contains placeholder fields `{BODY_PART}`, `{SKIN_TONE}`, and `{IMPERFECTION}` for manual customization.

### Body Part Presets
Each preset JSON file contains:
- `model` — `nano-banana-2`
- `prompt` — full optimized prompt string
- `negative_prompt` — what to exclude
- `parameters` — steps, CFG scale, sampler
- `magnific_upscale` — recommended Magnific settings
- `notes` — usage tips and animation ideas

---

## Tips for Maximum Realism

1. **Lighting matters** — specify soft, directional, or natural light in prompts
2. **Camera specs** — macro lens specs trick the model into fine-detail mode
3. **Name the imperfections** — "sebaceous filaments", "vellus hair", "sclera blood vessels" force micro-detail
4. **Negative prompts** — always exclude `plastic skin`, `airbrushed`, `smooth skin`
5. **Magnific Resemblance** — keep at 0.85+ to avoid the upscaler hallucinating new features
6. **Kling motion** — subtle is better; micro-movements read as more real than large gestures

---

## License

MIT
