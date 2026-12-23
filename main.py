import os

LINES = [
    "Cardamom Sandalwood, Weighed at the Sink",
    "Inspired by Santal 33 for home blending; this is not the real or original formula.",
    "Batch 50.0 g at 20% concentrate: perfumer alcohol 40.0 g plus concentrate 10.0 g.",
    "Top: cardamom oil 0.70 g, bergamot FCF oil 0.50 g, violet leaf accord 0.20 g.",
    "Heart: iris accord 1.10 g, violet accord 0.60 g.",
    "Base: sandalwood accord 3.40 g, Atlas cedarwood oil 1.30 g, ambroxan accord 1.00 g, leather accord 0.50 g, clean musk accord 0.70 g.",
    "Concentrate sums to 10.0 g; finished batch totals exactly 50.0 g.",
    "Weigh base, then heart, then top into clean glass; stir. Add alcohol, cap and shake until clear. Macerate dark and cool 2-4 weeks, shaking every few days. Rest 48 hours, paper-filter if cloudy, then bottle and label with date.",
    "Safety: obey each supplier IFRA limit and use less if lower. Patch test inner elbow 24-48 hours; stop if irritated. Avoid eyes and broken skin. Flammable: keep from flame, heat and children; do not ingest.",
]

TEXT = "\n".join(LINES) + "\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT, end="")


if __name__ == "__main__":
    main()
