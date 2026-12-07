"""Entry writer for the The One-Line Excuse-Off bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "The deploy didn't fail — the Redis cache simply achieved enlightenment and decided all keys are one key, so checkout showed everyone the same cart."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
