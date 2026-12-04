"""Write the office joke entry to the output directory."""

import os

JOKE = "Tom leaves Thursday, and the card going round the office has 47 signatures from people who never learned his surname \u2014 46 of them signed it 'mate'."

def main():
    # Gate self-check: exactly one sentence, 1-199 characters.
    assert 1 <= len(JOKE) <= 199, f"entry is {len(JOKE)} chars, must be 1-199"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
