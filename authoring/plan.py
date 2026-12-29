"""Stable book numbers and ID ranges. Numbers never depend on directory order."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOKS = [
    ("vehicles", 24, "Player vehicles"),
    ("parts", 185, "Vehicle parts & attachments"),
    ("cargo", 180, "Delivery cargo"),
    ("workshop", 95, "Garage & workshop"),
    ("buildings", 140, "Buildings & architectural kit"),
    ("routes", 105, "Roads, bridges & infrastructure"),
    ("nature", 130, "Vegetation & terrain"),
    ("street", 160, "Street & environmental props"),
    ("animals", 45, "Animals & wildlife"),
    ("people", 85, "People & wearables"),
    ("traffic", 55, "Traffic & service vehicles"),
    ("hazards", 65, "Obstacles & moving machinery"),
    ("landmarks", 55, "Landmarks & special locations"),
    ("keepsakes", 65, "Collectibles & decorations"),
    ("wreckage", 90, "Damage states & debris"),
    ("logistics", 21, "Loading & recovery stations"),
]
assert sum(n for _, n, _ in BOOKS) == 1500


def book(key):
    first = 1
    for i, (k, n, title) in enumerate(BOOKS, 1):
        if k == key:
            return f"{i:02}_{k}", first, n, title
        first += n
    raise ValueError(key)


if __name__ == "__main__":
    for key, _, _ in BOOKS:
        prefix, start, n, title = book(key)
        print(f"{prefix:18} {start:04}–{start+n-1:04}  {n:3}  {title}")
