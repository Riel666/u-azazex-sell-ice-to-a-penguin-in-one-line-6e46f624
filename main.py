"""One line of at most 199 characters that sells ice to a penguin.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "This is not the ice you walk on — it is small-batch glacier ice, hand-chilled by Antarctic wind and served with a tiny umbrella. Your neighbours are already queuing, and the emperor approves."


def main():
    assert 1 <= len(TEXT) <= 199, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
