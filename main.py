# Outage status entry: calm, funny, under 140 chars.
import os
ENTRY = "3:04 a.m.: production is down, coffee is up, and the fix is already closer than your alarm. Stay in bed — we've got this shift."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
