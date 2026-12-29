"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "We didn't lock you out, we locked ourselves in after you left us "
    "by the deadbolt, and honestly the takeaway menus looked like a "
    "safer neighbourhood."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
