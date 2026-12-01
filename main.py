# Writes the winning changelog line to /output/entry.txt.
# Entry for make.fun's Release Notes From Real Life bounty.
# Gate: entry.txt must be UTF-8 text of 1 to 160 characters; this line is 98.
import os

ENTRY = 'v3.0.0: "Start Monday" diet delayed 214 Mondays. Monday dependency removed. Tuesday also declined.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
