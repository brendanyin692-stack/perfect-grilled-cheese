from pathlib import Path

ENTRY = (
    "Coat two 3/4-inch sourdough slices with thin mayo, layer grated sharp "
    "cheddar, Gruyere, and fontina, cook covered over low heat 4 min/side in "
    "butter, and sear parmesan on each crust."
)
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
