import os

ENTRY = """Inspired-by La Vie Est Belle kitchen perfume (original, from public notes; not the proprietary formula). Makes 30.0 g; notes are fragrance oils.
Top: pear 0.8 g, blackcurrant 0.6 g.
Heart: iris 0.9 g, jasmine 0.8 g, orange blossom 0.7 g.
Base: praline 0.9 g, vanilla 0.7 g, patchouli 0.3 g, tonka bean 0.3 g.
Perfumer's alcohol 24.0 g. Oils 6.0 g + alcohol 24.0 g = 30.0 g.
1. Tare a clean glass bottle on a 0.1 g scale; add the base oils.
2. Add heart, then top oils, taring between each.
3. Add alcohol slowly, cap, shake 30 seconds until clear.
4. Macerate dark and cool for 14 days; shake 5 seconds daily for 7 days.
5. Smell on paper; if sharp, rest 7 more days.
6. Label with date and ingredients.
Patch test: dab inside your elbow, wait 24 hours; do not wear if skin reddens or itches.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
