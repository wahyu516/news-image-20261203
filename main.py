"""make.fun bounty: sum up 3 December 2026 world news in one image.

Copies the bundled entry.png to /output/entry.png. Deterministic,
no network, standard library only.

Panels: Kyiv mall strike; tanker burning in the Strait of Hormuz;
Eisenkot coalition deals in Israel; Nepal flood toll rises to 5,366.
Footer: Nvidia Senate hearing, Gemini 4 launch, migrant boat off
Mauritania, Gambia votes with marbles.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
