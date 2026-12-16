import os

# 3 A.M. outage status: every clause earns its characters.
text = (
    "3:07 A.M.: prod down, we're up so you needn't be. Cause "
    "cornered, fix deploying, coffee IV'd, pager fed. Update "
    "3:22. Sleep — night's ours."
)

assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
