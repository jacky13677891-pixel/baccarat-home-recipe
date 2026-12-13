"""Write the Baccarat Rouge 540 home recipe entry to /output/entry.txt."""
import os

# The recipe is built from short pieces so the file stays easy to read.
PARTS = [
    "BR540 at home \u2014 10 ml extrait, 20% concentrate.",
    "",
    "Blend, in drops, into a 10 ml amber bottle: saffron 3, jasmine absolute 6, amberwood 8, ambergris accord 4, fir balsam 5, cedarwood 6, ambroxan 4, oakmoss absolute 2, sugar-cane accord 3.",
    "That is 41 drops, about 2 ml of concentrate; top up with 8 ml perfumer\u2019s alcohol and shake.",
    "",
    "Order: base first \u2014 cedarwood, oakmoss, ambroxan, fir balsam \u2014 then heart \u2014 amberwood, ambergris \u2014 then top \u2014 saffron, jasmine \u2014 so the bright notes sit on the woods instead of under them.",
    "",
    "Macerate 14 days in a cool dark cupboard, shaking daily; chill 24 hours, then filter through coffee filter paper.",
    "",
    "Wear: 1\u20132 sprays on warm skin. It opens sweet saffron, dries down to burnt-sugar woods, and lasts 8+ hours.",
    "Store upright away from light. Buy the oils and absolutes from a perfumery supplier (Perfumer\u2019s Apprentice or Creating Perfumes); use ambergris accord, never real ambergris.",
]

ENTRY_TEXT = "\n".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 1000, "entry must be 1 to 1000 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
