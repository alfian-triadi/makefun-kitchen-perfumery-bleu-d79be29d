import os

# Citrus and mint over a cedar-sandalwood base; weights sum to 50 g.
LINES = [
    "Inspired-by Bleu de Chanel, 50 g bottle (about 13% oils)",
    "Lemon 1.2 g, grapefruit 1.0 g, mint 0.3 g, ginger 0.5 g, cedarwood 1.8 g, sandalwood 1.2 g, incense 0.6 g, perfumer's alcohol 43.4 g.",
    "1. Weigh cedarwood, sandalwood and incense into a clean glass bottle; swirl 1 minute.",
    "2. Add ginger, lemon, grapefruit and mint, then the alcohol. Cap and shake 30 seconds.",
    "3. Macerate 14 days in a dark cupboard, shaking 10 seconds daily for the first week.",
    "4. Rest 48 hours, then decant into a spray bottle, leaving any sediment behind.",
    "Safety: patch-test 1 spray on inner elbow and wait 24 hours; do not use if it burns or reddens.",
]

TEXT = "\n".join(LINES)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
