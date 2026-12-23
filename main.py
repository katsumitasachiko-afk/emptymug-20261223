import os
from pathlib import Path


ENTRY = (
    "3 PM. Your coffee mug. Empty since 11. Inching to the desk edge. "
    "Refill me by 4 or I roll off to Nina's. Her refills are a recurring meeting.\n"
)


def main():
    message, terminator = ENTRY[:-1], ENTRY[-1:]
    count = len(ENTRY)
    assert ENTRY.isascii(), "entry must be ASCII"
    assert terminator == "\n" and ENTRY.count("\n") == 1, "expected one final LF"
    assert message.isprintable() and message.strip(), "expected one nonblank printable line"
    assert 120 <= count <= 145, f"{count} characters outside the editorial band"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(ENTRY.encode("ascii"))
    entry_path.chmod(0o644)
    print(f"{count} characters including LF")


if __name__ == "__main__":
    main()
