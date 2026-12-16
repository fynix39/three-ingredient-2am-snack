import os

TEXT = """3-Minute Chili-Crisp Peanut Noodles

Exactly three ingredients: 85g plain instant noodles, 1½ tablespoons peanut butter, 2 teaspoons chili crisp.

1. Boil the noodles for 3 minutes, until just chewy. Drain.
2. Back in the hot pot, add the peanut butter and chili crisp.
3. Toss for 30 seconds, until the heat melts it all into a glossy sauce clinging to every strand.
4. Eat straight from the pot, twirling forkfuls.

Silky peanut, slow chili heat, crunchy bits in every bite. No chopping, no bowl — one pot to wash.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
