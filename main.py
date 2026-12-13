import os

# Revision pass (warmth/wit/voice/natural): exact time 6:47 and the
# mirror-visible toothpaste make it specific, "coffee's poured" is the
# caring act already done, and "Pay the kiss tax" puts the partner in
# motion before the payoff -- I'll fix your hair. Second pass: a colon
# after "love" reads like a real sticky note and scans faster in a
# mirror glance than the em dash; two beats, 96 chars, nothing to unpack.
NOTE = "6:47, love: toothpaste on your chin, coffee's poured. Pay the kiss tax, then I'll fix your hair."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
