"""Write the one-sentence debugging rule to /output/entry.txt."""

import os

RULE = (
    "If it passes locally and fails in prod, log version, timezone, "
    "flags, and one real input before editing code: most ghosts are "
    "mismatched assumptions wearing a stack trace."
)


def main() -> None:
    if not 1 <= len(RULE) <= 200 or not RULE.strip():
        raise ValueError(f"rule must be 1-200 non-blank characters, got {len(RULE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
