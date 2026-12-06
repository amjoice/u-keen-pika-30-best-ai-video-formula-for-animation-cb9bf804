import os

TEXT = """LOCK-3: same character, sound, look each scene
TEMPLATE: [CHAR]+[STYLE]+[ACTION]+[CAMERA]+[SOUND]; neg: morph, extra limbs, flicker.
TOOLS: Midjourney v6 > Runway Gen-4 > ElevenLabs > Suno > Resolve.
SETTINGS: 9:16 1080x1920, 24fps, 5s, seed 47291, ref ON, motion 5, Pixar 3D, warm light.
WORKFLOW: 1 sheet front/side/faces 2 lock seed+ref 3 generate 4 voice+score 5 QC: redo if scarf/eyes drift.
CHAR: Milo=small orange tabby, big green eyes, blue knitted scarf. Same sheet+seed+ref every scene.
SOUND: 1 voice: ElevenLabs warm meow (fixed ID). Design: rain loop+foley. Music: solo piano, same 4-note motif.
QUALITY: 1080x1920 24fps, one style, motion 5, slow push-in only.
S1: "Milo walks alone in rain, lantern unlit, push-in, rain, piano soft."
S2: "Milo lantern glows gold, rain=sparkles, push-in, chime, piano brighter."
S3: "Milo shares light, friends under big umbrella, meow, piano resolves."
CARRY: last frame N = first-frame ref N+1. Never change seed, sheet, voice, motif, settings."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
