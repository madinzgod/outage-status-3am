import os

# 3 A.M. outage status: calm, honest, caffeinated.
text = (
    "3 A.M.: prod down, we're up so you can stay down, cause "
    "cornered, fix deploying, ETA soon-ish, coffee critical, "
    "update in 15, pager fed."
)

assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
