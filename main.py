import os


SENTENCE = (
    "I hold a tiny funeral for Gerald the router, with two candles and a eulogy, "
    "then resurrect him by unplugging him for exactly ten seconds, "
    "like I was told an hour ago."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
