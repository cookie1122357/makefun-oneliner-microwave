"""The Microwave's Best Excuse — make.fun one-liner entry.

Writes the microwave's excuse to entry.txt. The microwave spun the plate,
hummed, beeped with pride — but heating was never in its job description.
"""

import os

ENTRY = (
    "I spun the plate, I hummed, I beeped with pride. "
    "The heating was never in my job description — "
    "take it up with the magnetron."
)

LIMIT = 280


def run() -> None:
    """Write ENTRY to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)."""
    if not (1 <= len(ENTRY) <= LIMIT):
        raise ValueError(
            f"ENTRY is {len(ENTRY)} characters; the gate allows "
            f"1-{LIMIT} characters only"
        )
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
