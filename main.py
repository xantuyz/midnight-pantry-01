import os
import sys

CARD = """Midnight Tuna-White Bean Skillet - 1 pan, 10 min, serves 1
Ratio: 1:2 drained tuna to drained beans.
Ingredients: 120g tuna in oil (save 1 tbsp oil); 240g canned white
beans, drained/rinsed; 40g crumbs; 1/2 onion, sliced thin;
1/2 tsp garlic powder; 1 tsp smoked paprika; 1/2 tsp chilli flakes;
2 tsp vinegar; 1/4 tsp salt.
1. Medium heat: crumbs in tuna oil, stir 2 min to deep gold. Plate.
2. Same pan, medium: onion + half the salt, 3 min, soft-edged. Garlic,
paprika, chilli in; stir 20 sec, fragrant not dark.
3. Beans + 60ml water; simmer 3 min. Mash 1/4 with a fork for a creamy
sauce; rest whole.
4. Low heat: fold in tuna flakes + vinegar; warm 1 min till steaming.
Rest of salt only if flat.
5. Bowl it, shower crumbs on top. Eat as is, or on toast.
Pro tip: tuna last, off the boil. Longer cooking shreds it to dry paste;
one gentle minute keeps flakes firm, beans creamy, crumbs crisp.
"""


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
