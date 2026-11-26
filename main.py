import os

LINE = "Dear younger me: the startup will die, the laptop will die, but the 3AM code you wrote will outlive them both. Delete it now, while you still can."

LIMIT = 200
if len(LINE) != 146 or len(LINE) > LIMIT:
    raise SystemExit(f"line must be 146 chars, got {len(LINE)}")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# One line, one breath, no second sentence — as the brief demands.
