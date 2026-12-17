"""Save the Burnt Rice: exactly three short steps, under 280 chars.

Writes the three-step rescue to /output/entry.txt.  The steps
protect the edible top layer: no stirring (which drags char up
and mashes grains), a clean transfer, and a brief steam-off
that vents the burnt smell without wetting the rice.
"""

import os

STEPS = [
    # Step 1: stop the scorching and keep the char where it is.
    "1. Off the heat at once; never stir or scrape, or char "
    "spreads everywhere.",
    # Step 2: lift only the clean top layer into a fresh vessel.
    "2. Spoon the pale top into a warm bowl, stopping well above "
    "the browned bottom; leave dark grains behind.",
    # Step 3: vent residual smoke, then rest so grains stay separate.
    "3. Cover with a damp cloth 5 minutes to draw off smoke, "
    "fluff once with a fork, serve.",
]


def build_entry():
    """Join the three numbered steps, one per line."""
    return "\n".join(STEPS) + "\n"


def main():
    text = build_entry()
    assert 1 <= len(text) <= 280, len(text)
    assert text.count("\n") == 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
