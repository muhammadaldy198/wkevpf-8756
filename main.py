import os

TEXT = "I failed the bus CAPTCHA twice, then stubbed my toe at 3am and invented a swear, specifically for the IKEA bedframe."


def main():
    assert 1 <= len(TEXT) <= 250 and "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
