# One-sentence entry: the lie you tell yourself every morning.
import os

ENTRY = "Tomorrow I'll rise at six, exercise, and become a person who has their life together — whispered nightly by someone currently negotiating a peace treaty with the snooze button."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
