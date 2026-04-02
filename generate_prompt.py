#!/usr/bin/env python3
"""
Realism Formula - Interactive Prompt Generator
Generates ready-to-use JSON prompts for nano-banana-2 model with Magnific upscale settings.
"""

import json
import os

BODY_PARTS = ["ear", "forehead", "lips", "eye", "neck_tattoo", "bandaid", "custom"]

SKIN_TONES = [
    "fair",
    "light",
    "medium",
    "olive",
    "tan",
    "dark",
    "deep",
]

IMPERFECTIONS = [
    "fine wrinkles and expression lines",
    "visible pores and sebaceous filaments",
    "freckles and sun spots",
    "stubble and fine hairs",
    "dry flaky skin patches",
    "oily skin texture",
    "acne and blemishes",
    "redness and skin discoloration",
    "under-eye circles and puffiness",
    "stretch marks",
    "custom",
]

TEMPLATE = {
    "model": "nano-banana-2",
    "parameters": {
        "width": 1024,
        "height": 1024,
        "steps": 50,
        "cfg_scale": 7.5,
        "sampler": "DPM++ 2M Karras",
    },
    "magnific_upscale": {
        "scale": 4,
        "mode": "photo",
        "creativity": 0.3,
        "hdr": 0.5,
        "resemblance": 0.9,
        "fractality": 0.5,
    },
}


def choose_from_list(options, prompt_text):
    print(f"\n{prompt_text}")
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")
    while True:
        try:
            choice = int(input("Enter number: ").strip())
            if 1 <= choice <= len(options):
                return options[choice - 1]
            print(f"Please enter a number between 1 and {len(options)}.")
        except ValueError:
            print("Please enter a valid number.")


def load_preset(body_part):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    preset_path = os.path.join(script_dir, "prompts", f"{body_part}.json")
    if os.path.exists(preset_path):
        with open(preset_path) as f:
            return json.load(f)
    return None


def build_prompt(body_part, skin_tone, imperfection):
    preset = load_preset(body_part)
    if preset and body_part != "custom":
        # Inject skin tone and imperfection into preset prompt
        base_prompt = preset.get("prompt", "")
        # Replace generic skin tone mention if present, otherwise append
        if "natural skin tone" in base_prompt:
            base_prompt = base_prompt.replace("natural skin tone", f"{skin_tone} skin tone")
        else:
            base_prompt = base_prompt.rstrip(", ") + f", {skin_tone} skin tone"

        if imperfection and imperfection != "none":
            base_prompt = base_prompt.rstrip(", ") + f", featuring {imperfection}"

        result = dict(TEMPLATE)
        result["body_part"] = body_part
        result["prompt"] = base_prompt
        result["negative_prompt"] = preset.get("negative_prompt", "")
        result["parameters"] = dict(TEMPLATE["parameters"])
        result["magnific_upscale"] = dict(TEMPLATE["magnific_upscale"])
        if "notes" in preset:
            result["notes"] = preset["notes"]
        return result

    # Custom / fallback
    prompt = (
        f"Hyper-realistic close-up photograph of a human {body_part} with {skin_tone} skin tone, "
        f"showing {imperfection}, 4K ultra-detailed, natural studio lighting, "
        f"shot on Canon EOS R5 with 100mm macro lens, photorealistic skin texture with visible pores, "
        f"fine hairs, and subtle color variation, cinematic depth of field"
    )
    negative_prompt = (
        "cartoon, illustration, painting, drawing, anime, cgi, 3d render, plastic skin, "
        "smooth skin, airbrushed, overly edited, makeup, fake, unrealistic, blurry, "
        "low quality, watermark, text, signature"
    )
    result = dict(TEMPLATE)
    result["body_part"] = body_part
    result["prompt"] = prompt
    result["negative_prompt"] = negative_prompt
    result["parameters"] = dict(TEMPLATE["parameters"])
    result["magnific_upscale"] = dict(TEMPLATE["magnific_upscale"])
    return result


def main():
    print("=" * 60)
    print("  REALISM FORMULA - Prompt Generator")
    print("  nano-banana-2 + Magnific AI + Kling 2.6")
    print("=" * 60)

    # Body part
    body_part = choose_from_list(BODY_PARTS, "Select body part:")
    if body_part == "custom":
        body_part = input("Enter custom body part: ").strip().lower().replace(" ", "_")

    # Skin tone
    skin_tone = choose_from_list(SKIN_TONES, "Select skin tone:")

    # Imperfection
    imperfection = choose_from_list(IMPERFECTIONS, "Select imperfection / skin detail:")
    if imperfection == "custom":
        imperfection = input("Describe the imperfection or detail: ").strip()

    # Build prompt
    result = build_prompt(body_part, skin_tone, imperfection)

    print("\n" + "=" * 60)
    print("  GENERATED PROMPT")
    print("=" * 60)
    output = json.dumps(result, indent=2)
    print(output)

    # Optionally save
    save = input("\nSave to file? (y/n): ").strip().lower()
    if save == "y":
        filename = f"{body_part}_{skin_tone}_{imperfection[:20].replace(' ', '_')}.json"
        filename = "".join(c for c in filename if c.isalnum() or c in ("_", "-", "."))
        with open(filename, "w") as f:
            f.write(output)
        print(f"Saved to {filename}")

    print("\nWorkflow reminder:")
    print("  1. InVideo AI   — generate base video or image")
    print("  2. nano-banana-2 — run this JSON prompt for hyper-realistic still")
    print("  3. Magnific AI  — upscale 4x with settings above")
    print("  4. Kling 2.6    — animate the upscaled image")


if __name__ == "__main__":
    main()
