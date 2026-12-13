"""Baccarat Rouge 540 home recipe: one 10 g atomizer, weighed, not guessed."""

TITLE = "Burnt-Sugar Rouge by the Centigram"

LINES = [
    "Weigh, don't drop: 0.01g scale, perfumery-supplier aroma chemicals, one 10g atomizer, from the public notes only.",
    "Concentrate 2.00g: Hedione 0.52 (jasmine air), amberwood 0.44, ambroxan 0.30 (ambergris warmth), ethyl maltol 0.20 (burnt sugar cane), fir balsam 0.18, cedar 0.14, jasmine abs. 10% 0.12, oakmoss abs. 10% 0.06, Safraleine 0.04 (saffron).",
    "Warm 8.00g perfumer's alcohol in a water bath; dissolve both crystals fully, or grains dose unevenly for weeks. Off heat add fir balsam, oakmoss, cedar, amberwood, Hedione, then jasmine and Safraleine last, uncooked: 10.00g at 20%, extrait.",
    "Macerate capped and dark 14 days, shaking daily week one. Day-7 blotter: saffron biting, sugar apart like candy? Wait. Ready reads as one warm amber, not nine ingredients.",
    "Patch-test inner elbow 24h; skip broken/shaved skin. Two sprays, chest and wrist, unrubbed. Store upright, dark, cool. Smell little at first? This amber reaches others before its wearer.",
]


def entry_text() -> str:
    return TITLE + "\n" + "\n".join(LINES) + "\n"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry_text())


if __name__ == "__main__":
    main()
