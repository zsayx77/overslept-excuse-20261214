import os

EXCUSE = (
    "My 6 a.m. alarm woke dream-me, who showered, commuted and worked. "
    "I refused the unpaid rerun."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
