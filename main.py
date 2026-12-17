import os

ENTRY = (
    "Day 7 without water, so I've updated my will: "
    "the cactus gets my sunlight, and you get custody of my dust."
)


def validate(text):
    assert 1 <= len(text) <= 160, "entry must be 1..160 characters"
    assert text == text.strip() and text.strip(), "entry must not be blank or padded"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    lowered = text.lower()
    assert "http" not in lowered and "www." not in lowered, "entry must not contain links"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
