"""Creates and loads a sample product catalogue."""
import csv
import random
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "data" / "products.csv"


def ensure_sample_data(n=2000, seed=6):
    if FILE.exists():
        return
    FILE.parent.mkdir(exist_ok=True)
    rng = random.Random(seed)
    rows = [(f"Item-{i}", f"Seller-{rng.randint(1, 50)}", rng.randint(100, 99999))
            for i in range(n - 20)]
    rows += rng.sample(rows, 20)          # 20 deliberate duplicate listings
    rng.shuffle(rows)
    with FILE.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "seller", "revenue"])
        writer.writerows(rows)


def load_products():
    with FILE.open(newline="") as f:
        return [(r["title"], r["seller"], int(r["revenue"])) for r in csv.DictReader(f)]
