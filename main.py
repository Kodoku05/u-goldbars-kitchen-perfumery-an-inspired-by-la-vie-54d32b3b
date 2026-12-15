from pathlib import Path


ENTRY = """GOURMAND FLOOR | 20g
Original inspired by La Vie Est Belle's public notes, not its formula.
4g skin-safe, alcohol-soluble fragrance oils (20%).
Set a 30ml glass spray bottle on a 0.1g kitchen scale. Zero before each addition. Use pipettes.
1 Base: praline 0.5g, vanilla 0.4g, tonka bean 0.2g. Shade this sweet floor with patchouli 0.2g.
2 Heart: powdery iris 0.7g, jasmine 0.6g, orange blossom 0.4g.
3 Top: blackcurrant 0.5g, pear 0.5g last for sparkle. Swirl 20s.
4 Funnel in 16g perfumer's alcohol. Cap, shake 30s. Date label.
Rest in a dark cupboard 7 days. Shake 10s daily on days 1-3, then leave still.
Wear day 7, best after day 14. 2 sprays on wrists or neck. Don't rub.
Patch-test one spray inside your elbow and wait 24 hours, washing it off and skipping wear if it itches or reddens."""


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY))
