# Outage status entry: calm night-shift reassurance.
from pathlib import Path

line = "3 a.m. update: the site is napping, the engineers are not, and the fix is already warming up. Sleep well — we've got the night shift."
target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(line + "\n", encoding="utf-8")
