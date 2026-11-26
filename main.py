"""One-line entry for the Rename the Planet bounty on make.fun.

The program prints a single funny line and writes the same line to
/output/entry.txt so the house judge can read it.
"""

# The Great Red Spot has outlasted every argument anyone ever started,
# which is exactly how a group chat behaves.
LINE = "Jupiter is now The Group Chat, because its storm has been raging for 300 years and nobody remembers what started it."

assert "\n" not in LINE
assert 1 <= len(LINE) <= 200

print(LINE)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
except OSError:
    pass
