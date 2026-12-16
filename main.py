# Outage status entry, revised: calm night-shift line.
import os
ENTRY = "3 a.m. update: the site is napping, the engineers are not, and the fix is already warming up. Sleep well — we've got the night shift."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
