"""Download site images to images/ for offline / regional access."""
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

# url -> filename (unique assets)
IMAGES = {
    "hero-home.jpg": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=1200&q=80&auto=format&fit=crop",
    "smart-home-hero.jpg": "https://images.unsplash.com/photo-1558002038-1055907df827?w=1200&q=80&auto=format&fit=crop",
    "smart-home-climate.jpg": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=1200&q=80&auto=format&fit=crop",
    "smart-home-speaker.jpg": "https://images.unsplash.com/photo-1543512214-318855644050?w=1200&q=80&auto=format&fit=crop",
    "smart-home-lights.jpg": "https://images.unsplash.com/photo-1565187929116-4857e0b711a7?w=1200&q=80&auto=format&fit=crop",
    "smart-home-security.jpg": "https://images.unsplash.com/photo-1560185127-0edb0e67c098?w=1200&q=80&auto=format&fit=crop",
    "smart-home-tablet.jpg": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=1200&q=80&auto=format&fit=crop",
    "kitchen-hero.jpg": "https://images.unsplash.com/photo-1556911220-bff31c812dba?w=1200&q=80&auto=format&fit=crop",
    "kitchen-prep.jpg": "https://images.unsplash.com/photo-1556910103-1c02745aae4d?w=1200&q=80&auto=format&fit=crop",
    "kitchen-processor.jpg": "https://images.unsplash.com/photo-1556911220-bff31c812dba?w=1200&q=80&auto=format&fit=crop",
    "kitchen-pressure.jpg": "https://images.unsplash.com/photo-1585515328863-4c4d49b4b9b3?w=1200&q=80&auto=format&fit=crop",
    "kitchen-coffee.jpg": "https://images.unsplash.com/photo-1511920170033-f8396924c348?w=1200&q=80&auto=format&fit=crop",
    "kitchen-chef-card.jpg": "https://images.unsplash.com/photo-1556910103-1c02745aae4d?w=800&q=80&auto=format&fit=crop",
    "health-hero.jpg": "https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=1200&q=80&auto=format&fit=crop",
    "health-meal.jpg": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=1200&q=80&auto=format&fit=crop",
    "health-outdoor.jpg": "https://images.unsplash.com/photo-1476480862126-209a8db1dadc?w=1200&q=80&auto=format&fit=crop",
    "health-bedroom.jpg": "https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?w=1200&q=80&auto=format&fit=crop",
    "health-yoga.jpg": "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=1200&q=80&auto=format&fit=crop",
    "office-hero.jpg": "https://images.unsplash.com/photo-1497366216548-37526070297c?w=1200&q=80&auto=format&fit=crop",
    "office-desk.jpg": "https://images.unsplash.com/photo-1486312338219-ce68d2c6f44d?w=1200&q=80&auto=format&fit=crop",
    "office-team.jpg": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=1200&q=80&auto=format&fit=crop",
    "office-laptop.jpg": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=1200&q=80&auto=format&fit=crop",
    "office-break.jpg": "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?w=1200&q=80&auto=format&fit=crop",
    "apartment-hero.jpg": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=1200&q=80&auto=format&fit=crop",
    "apartment-studio.jpg": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=1200&q=80&auto=format&fit=crop",
    "apartment-bright.jpg": "https://images.unsplash.com/photo-1484154218962-a197022b5858?w=1200&q=80&auto=format&fit=crop",
    "apartment-storage.jpg": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=1200&q=80&auto=format&fit=crop",
    "apartment-kitchen.jpg": "https://images.unsplash.com/photo-1556911220-bff31c812dba?w=1200&q=80&auto=format&fit=crop",
    "apartment-bedroom.jpg": "https://images.unsplash.com/photo-1540518614846-7eded433c457?w=1200&q=80&auto=format&fit=crop",
    "finance-hero.jpg": "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=1200&q=80&auto=format&fit=crop",
    "finance-budget.jpg": "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=1200&q=80&auto=format&fit=crop",
    "finance-calculator.jpg": "https://images.unsplash.com/photo-1554224155-8d04a666ae11?w=1200&q=80&auto=format&fit=crop",
    "finance-chart.jpg": "https://images.unsplash.com/photo-1642790106118-060aa69a8980?w=1200&q=80&auto=format&fit=crop",
    "finance-dashboard.jpg": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=1200&q=80&auto=format&fit=crop",
    "product-speaker.jpg": "https://images.unsplash.com/photo-1545454675-3531b543e6be?w=400&q=80&auto=format&fit=crop",
    "product-gym.jpg": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=400&q=80&auto=format&fit=crop",
    "product-skincare.jpg": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400&q=80&auto=format&fit=crop",
}

HEADERS = {"User-Agent": "DailyDivergence/1.0 (local setup)"}


def main():
    ok, fail = 0, 0
    for name, url in IMAGES.items():
        dest = OUT / name
        if dest.exists() and dest.stat().st_size > 8000:
            print(f"skip {name}")
            ok += 1
            continue
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as r:
                dest.write_bytes(r.read())
            print(f"ok   {name} ({dest.stat().st_size} bytes)")
            ok += 1
        except Exception as e:
            print(f"fail {name}: {e}")
            fail += 1
    print(f"\nDone: {ok} ok, {fail} failed -> {OUT}")


if __name__ == "__main__":
    main()
