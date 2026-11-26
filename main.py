# Write only the single-sentence bounty entry to the requested output directory.
import os
from pathlib import Path

LINE = "One star: Earth's customs made me declare every tentacle, but the koshari—lentils, rice, and crisp onions in one glorious gravity-proof heap—has delayed my departure by three orbits."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as entry:
    entry.write(LINE)
