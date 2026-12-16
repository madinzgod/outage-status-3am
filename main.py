import os

# 3 A.M. outage status: one calm line.
text = (
    "We're down at 3 A.M., cause identified, fix in progress. No "
    "action needed from you - coffee is doing its job on our end."
)

assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
