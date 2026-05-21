"""Replace remote Unsplash URLs with local images/ paths."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# substring in old URL -> local filename
REPLACEMENTS = [
    ("photo-1600210492486", "hero-home.jpg"),
    ("photo-1558002038", "smart-home-hero.jpg"),
    ("photo-1558618666", "smart-home-climate.jpg"),
    ("photo-1513694203232", "smart-home-speaker.jpg"),
    ("photo-1565814636199", "smart-home-lights.jpg"),
    ("photo-1557324232", "smart-home-security.jpg"),
    ("photo-1557597774", "smart-home-security.jpg"),
    ("photo-1593784991095", "smart-home-tablet.jpg"),
    ("photo-1556911220", "kitchen-hero.jpg"),
    ("photo-1556909114", "kitchen-prep.jpg"),
    ("photo-1556910103", "kitchen-chef-card.jpg"),
    ("photo-1565538810644", "kitchen-chef-card.jpg"),
    ("photo-1574623452339", "kitchen-processor.jpg"),
    ("photo-1585515328863", "kitchen-pressure.jpg"),
    ("photo-1584995586446", "kitchen-pressure.jpg"),
    ("photo-1511920170033", "kitchen-coffee.jpg"),
    ("photo-1490645935967", "health-hero.jpg"),
    ("photo-1512621776951", "health-meal.jpg"),
    ("photo-1571019614242", "health-outdoor.jpg"),
    ("photo-1476480862126", "health-outdoor.jpg"),
    ("photo-1541781774459", "health-bedroom.jpg"),
    ("photo-1544367567", "health-yoga.jpg"),
    ("photo-1497366216548", "office-hero.jpg"),
    ("photo-1486312338219", "office-desk.jpg"),
    ("photo-1522071820081", "office-team.jpg"),
    ("photo-1611224923853", "office-laptop.jpg"),
    ("photo-1498050108023", "office-laptop.jpg"),
    ("photo-1504384308090", "office-break.jpg"),
    ("photo-1502672260266", "apartment-hero.jpg"),
    ("photo-1522708323590", "apartment-studio.jpg"),
    ("photo-1616046229415", "apartment-bright.jpg"),
    ("photo-1484154218962", "apartment-bright.jpg"),
    ("photo-1555041469", "apartment-storage.jpg"),
    ("photo-1556909212", "apartment-kitchen.jpg"),
    ("photo-1631889993959", "apartment-bedroom.jpg"),
    ("photo-1522771739844", "apartment-bedroom.jpg"),
    ("photo-1540518614846", "apartment-bedroom.jpg"),
    ("photo-1579621970563", "finance-hero.jpg"),
    ("photo-1554224155", "finance-budget.jpg"),
    ("photo-1579621970795", "finance-calculator.jpg"),
    ("photo-1554224154", "finance-calculator.jpg"),
    ("photo-1611974789855", "finance-chart.jpg"),
    ("photo-1642790106118", "finance-chart.jpg"),
    ("photo-1460925895917", "finance-dashboard.jpg"),
    ("photo-1543512214", "product-speaker.jpg"),
    ("photo-1545454675", "product-speaker.jpg"),
    ("photo-1517836357463", "product-gym.jpg"),
    ("photo-1556228720", "product-skincare.jpg"),
]

import re

URL_RE = re.compile(
    r"https://images\.unsplash\.com/[^\"')]+",
    re.IGNORECASE,
)


def local_path(html_path: Path, filename: str) -> str:
    if "articles" in html_path.parts:
        return f"../images/{filename}"
    return f"images/{filename}"


def replace_in_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    original = text
    count = 0

    def sub_url(match):
        nonlocal count
        url = match.group(0)
        for key, fname in REPLACEMENTS:
            if key in url:
                count += 1
                return local_path(path, fname)
        return url

    text = URL_RE.sub(sub_url, text)
    if text != original:
        path.write_text(text, encoding="utf-8")
    return count


def main():
    total = 0
    for html in ROOT.rglob("*.html"):
        n = replace_in_file(html)
        if n:
            print(f"{html.relative_to(ROOT)}: {n} urls")
            total += n
    print(f"Total replacements: {total}")


if __name__ == "__main__":
    main()
