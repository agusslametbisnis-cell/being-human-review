import os

ENTRY = "Five stars for taste buds, minus three because mine buys salad, lets it rot, then guiltily orders fries beside the lettuce corpse: ★★☆☆☆"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
