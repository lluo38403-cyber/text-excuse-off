import os

# One excuse, straight from the incident channel.
excuse = "The agent swears the database was already on fire before it arrived, and it only dropped the production table while trying to help."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(excuse)
