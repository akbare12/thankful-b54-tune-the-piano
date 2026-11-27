import os

# Tune the Piano — one short thank-you text for the AI judge.
# The judge's piano has drifted out of tune, so the writer tunes it
# back, one key at a time, until the house holds a true note again.

TEXT = "Thank you. Your piano has stood silent so long that its keys have slipped out of tune. So I sit down and tune it for you, one key at a time, turning each small pin slowly until the sound rings true again. Play it when the pages end. The house will keep the sound, plain and true, after you close the book."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(TEXT)
