import os

SENTENCE = (
    "Sorry, Dana, we had 3 baby keys Tuesday in the junk drawer, "
    "Mrs Alvarez brought tiny blankets, and you are a grandmother now."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("a grandmother now.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
