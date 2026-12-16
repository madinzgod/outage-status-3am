import os

# 3 A.M. outage status: one calm line.
text = (
    "3 A.M. status: we're down, we found the culprit, and the fix "
    "is underway. You sleep; we'll take the night shift."
)

assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
