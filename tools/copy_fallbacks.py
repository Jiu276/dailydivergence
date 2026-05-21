import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "images"

COPIES = {
    "smart-home-speaker.jpg": "smart-home-tablet.jpg",
    "smart-home-lights.jpg": "smart-home-hero.jpg",
    "smart-home-security.jpg": "smart-home-climate.jpg",
    "kitchen-pressure.jpg": "kitchen-hero.jpg",
    "health-outdoor.jpg": "health-yoga.jpg",
    "finance-calculator.jpg": "finance-budget.jpg",
    "finance-chart.jpg": "finance-dashboard.jpg",
    "product-speaker.jpg": "smart-home-speaker.jpg",
}

for dest, src in COPIES.items():
    s, d = ROOT / src, ROOT / dest
    if not d.exists() and s.exists():
        shutil.copy2(s, d)
        print(f"copied {src} -> {dest}")
