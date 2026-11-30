from PIL import Image
from pathlib import Path
import sys
sys.stdout.reconfigure(encoding="utf-8")
for folder in ["docs/screenshots", "docs/diagrams"]:
    print("==", folder)
    for p in sorted(Path(folder).glob("*.png")):
        im = Image.open(p)
        print(f"{p.name:40s} {im.width}x{im.height}  {im.width/im.height:.2f}")
