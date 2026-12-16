import os

# 3 A.M. outage status: one calm line.
text = (
    "3 A.M.: production fell over, we caught it, cause found, "
    "fix rolling out. Stay in bed - the pager chose us, and "
    "coffee did too."
)

assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
