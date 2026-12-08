"""Write one sentence naming the best instant-noodle upgrade.

Candidates considered:
1. Bloom the seasoning and chilli flakes in hot oil before adding
   water, so the broth tastes toasted and aromatic instead of dusty.
2. Finish with a squeeze of lime, because acid wakes up salt and fat.
3. Whisk the seasoning with an egg yolk and mayo, then temper with
   starchy noodle water into a glossy, clinging emulsion.

Why the final won: blooming and acid both help, but the yolk-mayo
emulsion changes the bowl's whole texture -- thin, salty water becomes
a silky broth that coats every strand, the way a long-simmered
tonkotsu does. It is a real, kitchen-tested trick (egg yolk plus
mayonnaise plus hot starchy water), needs no extra cooking, and a
food writer can feel it: glossy, silky, clinging, steaming.

Deterministic, stdlib only, no network.
"""

import os

# v2 revision: v1's "a spoon of mayo" and "temper in" were vague.
# Naming Kewpie, the raw yolk, and streaming in steaming water makes
# the method exact and adds heat; "broth ... clings" replaces the
# flatter "clinging to every strand" so the texture lands harder.
SENTENCE = (
    "Whisk the seasoning with a raw yolk and a spoonful of Kewpie "
    "mayo, then stream in steaming, starchy noodle water until the "
    "broth turns glossy, silky, and clings like tonkotsu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
