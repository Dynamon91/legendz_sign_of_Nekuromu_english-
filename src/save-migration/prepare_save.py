"""Make a separate 128 KiB battery save for the English Legendz Virtual Doll patch."""
import argparse
from pathlib import Path

BANK_SIZE = 64 * 1024
ERASED_BANK = b'\xff' * BANK_SIZE
ZERO_BANK = bytes(BANK_SIZE)


def prepare(raw: bytes) -> tuple[bytes, str]:
    """Preserve the complete native bank and refuse unknown upper-bank contents."""
    if len(raw) not in (BANK_SIZE, 2 * BANK_SIZE):
        raise ValueError("Expected a raw 64 or 128 KiB battery save, not a save state.")
    if not raw.startswith(b'TAKA'):
        raise ValueError("The Legendz save header is missing. No copy was written.")
    lower = raw[:BANK_SIZE]
    if len(raw) == BANK_SIZE:
        return lower + ERASED_BANK, "Padded the missing flash bank with erased bytes."
    upper = raw[BANK_SIZE:]
    if upper == ZERO_BANK:
        return lower + ERASED_BANK, "Replaced a fully zero-filled upper bank with erased bytes."
    raise ValueError("This 128 KiB save already has a nonzero upper bank. Use it as-is; do not strip it.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path, help="existing .sav or .srm")
    parser.add_argument("prepared", type=Path, help="new output file; must not exist")
    args = parser.parse_args()
    try:
        # Read before opening output; exclusive create protects even aliases.
        result, message = prepare(args.original.read_bytes())
        with args.prepared.open("xb") as target:
            target.write(result)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(message)
    print(f"Created {args.prepared}. Original unchanged.")
    print("A missing virtual Doll record from an earlier departure cannot be restored.")


if __name__ == "__main__":
    main()
