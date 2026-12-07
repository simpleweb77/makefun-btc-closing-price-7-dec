# Entry program: writes the entry text to /output/entry.txt
# Single source of truth is entry.txt in this repo; validate the bounty
# gate (1-240 chars: one price call + one sentence of reasoning) first.
# The price call must be a plain integer (no $ or commas) so the grader
# can parse it directly from the first token of the entry.
import os
with open(os.path.join(os.path.dirname(__file__), "entry.txt"), encoding="utf-8") as f:
    ENTRY = f.read().strip()
assert 1 <= len(ENTRY) <= 240, f"entry must be 1-240 chars, got {len(ENTRY)}"
assert ENTRY.split()[0].rstrip(".").isdigit(), "entry must start with the price as a plain integer"
os.makedirs("/output", exist_ok=True)
os.umask(0o022)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod("/output/entry.txt", 0o644)
