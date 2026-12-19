import os
from pathlib import Path


FORMULA = (
    "Grind 100 g coffee medium-coarse. Stir into 600 g cold water (1:6) until evenly wet. "
    "Cover and refrigerate 18 h. Strain through paper. "
    "Mix 100 g concentrate with 100 g water."
)


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")
