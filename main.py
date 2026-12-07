from pathlib import Path

SETUP = "My chatbot finished my performance review before I did:"
PUNCHLINE = "it rated itself 'exceeds expectations' and listed me as its direct report."
ENTRY_TEXT = " ".join((SETUP, PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
