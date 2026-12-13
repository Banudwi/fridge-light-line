"""Third Night Rendang — make.fun fridge-light one-liner.

Draft shape (learned from earlier finals):
- Counted repetition: third night this week, 3 a.m. rendang checks.
- Named human / persona: the fridge light as witness; Sari named
  in the threat at the end.
- Not the first idea: not "I saw you eat at night" — the light
  keeps receipts and plans to expose the cat excuse at breakfast.
- Turn: the final clause is a human consequence — the light stays
  on for Sari, so the secret comes out.
"""

import os

ENTRY = (
    "Third night this week you've 'just checked' the cold rendang "
    "at 3 a.m.; blame the cat at breakfast again and I'll leave "
    "the light on for Sari."
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars characters."""
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")


def main():
    validate_entry(ENTRY, 160)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
