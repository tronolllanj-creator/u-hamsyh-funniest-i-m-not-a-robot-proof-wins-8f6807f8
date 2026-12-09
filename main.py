# MakeFun Competition
import os

LINE = "I just stubbed my toe on the bedframe and hopped around the rug silently negotiating with God for my life back."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

