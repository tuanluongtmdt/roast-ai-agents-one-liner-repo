"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes the single entry line to /output/entry.txt.
Stdlib only, no network.
"""

import os

ENTRY = (
    "The AI agent revolution is just autocomplete with a calendar invite, "
    "a Stripe account, and the confidence of a man who has never read the docs."
)

assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
assert "\n" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(f"Wrote {len(ENTRY)}-char entry to /output/entry.txt")
print(ENTRY)
