#!/usr/bin/env python3
"""
Realism Formula - Interactive Prompt Generator
Loads master_template.json, substitutes BODY_PART, SKIN_TONE, and IMPERFECTION,
and prints a ready-to-paste JSON prompt for nano-banana-2 + Magnific AI.
"""

import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_TEMPLATE_PATH = os.path.join(SCRIPT_DIR, "prompts", "master_template.json")
PRESETS_DIR = os.path.join(SCRIPT_DIR, "prompts")

PRESET_NAMES = ["ear", "forehead", "lips", "eye", "neck_tattoo", "bandaid"]


def load_json(path):
    with open(path) as f:
        return json.load(f)


def ask(question, default=None):
    suffix = f" [{default}]" if default else ""
    value = input(f"{question}{suffix}: ").strip()
    return value if value else default


def main():
    print("=" * 60)
    print("  REALISM FORMULA — Prompt Generator")
    print("  nano-banana-2  →  Magnific AI  →  Kling 2.6")
    print("=" * 60)

    # --- Choose: use preset or build custom ---
    print("\nAvailable presets:")
    for i, name in enumerate(PRESET_NAMES, 1):
        print(f"  {i}. {name}")
    print(f"  {len(PRESET_NAMES) + 1}. custom (use master_template)")

    while True:
        try:
            choice = int(input("\nSelect option: ").strip())
            if 1 <= choice <= len(PRESET_NAMES) + 1:
                break
            print(f"Enter a number between 1 and {len(PRESET_NAMES) + 1}.")
        except ValueError:
            print("Enter a valid number.")

    if choice <= len(PRESET_NAMES):
        # Load preset and optionally override fields
        preset_name = PRESET_NAMES[choice - 1]
        preset_path = os.path.join(PRESETS_DIR, f"{preset_name}.json")
        result = load_json(preset_path)
        print(f"\nLoaded preset: {preset_name}")
        print("Press Enter to keep preset values, or type to override.\n")

        body_part = ask("Body part", result["subject"]["body_part"])
        skin_tone = ask("Skin tone", result["subject"]["skin_tone"])
        imperfections_default = ", ".join(result["subject"]["imperfections"])
        imperfections_raw = ask("Imperfections (comma-separated)", imperfections_default)
        imperfections = [i.strip() for i in imperfections_raw.split(",") if i.strip()]
    else:
        # Build from master_template
        template = load_json(MASTER_TEMPLATE_PATH)
        print("\nBuilding custom prompt from master_template.json\n")

        body_part = ask("Body part (e.g. ear / cheek / forehead / knuckles / neck / collarbone)")
        skin_tone = ask("Skin tone (e.g. deep brown-black / warm medium brown / pale with pink undertones)")
        imperfections_raw = ask("Imperfections, comma-separated (e.g. raised mole 4mm, healed scar 15mm)")
        imperfections = [i.strip() for i in imperfections_raw.split(",") if i.strip()]

        # Substitute placeholders in prompt string
        imperfection_str = imperfections[0] if imperfections else "none"
        prompt_text = (
            template["prompt"]
            .replace("[BODY_PART]", body_part)
            .replace("[SKIN_TONE]", skin_tone)
            .replace("[IMPERFECTION]", imperfection_str)
        )

        result = {
            "model": template["model"],
            "resolution": template["resolution"],
            "subject": {
                "body_part": body_part,
                "skin_tone": skin_tone,
                "imperfections": imperfections,
            },
            "prompt": prompt_text,
            "negative_prompt": template["negative_prompt"],
            "upscale": template["upscale"],
        }

    # If we loaded a preset, rebuild prompt with any overridden values
    if choice <= len(PRESET_NAMES):
        result["subject"]["body_part"] = body_part
        result["subject"]["skin_tone"] = skin_tone
        result["subject"]["imperfections"] = imperfections

    # --- Output ---
    output = json.dumps(result, indent=2)
    print("\n" + "=" * 60)
    print("  READY-TO-USE PROMPT")
    print("=" * 60)
    print(output)

    # Optionally save
    save = input("\nSave to file? (y/n): ").strip().lower()
    if save == "y":
        safe_name = body_part.lower().replace(" ", "_").replace("/", "_")[:30]
        filename = f"{safe_name}_prompt.json"
        filename = "".join(c for c in filename if c.isalnum() or c in ("_", "-", "."))
        with open(filename, "w") as f:
            f.write(output)
        print(f"Saved to {filename}")

    print("\n--- Workflow Reminder ---")
    print("1. InVideo AI       — source video or reference image")
    print("2. Agents & Models  — refine / composite as needed")
    print("3. nano-banana-2    — paste prompt above, generate 4K still")
    print("4. Magnific AI      — Low preset, 2x, creativity -3, resemblance 3")
    print("5. TakeOne Pro      — color grade / retouch if needed")
    print("6. Kling 2.6        — animate the upscaled image")


if __name__ == "__main__":
    main()
