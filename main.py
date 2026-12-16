import os

# 3 A.M. outage status: one calm line.
text = (
    "It's 3 A.M., production is down, and our on-call engineer is "
    "awake so you don't have to be. Fix in progress, updates here."
)

assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
