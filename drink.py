"""Everyone may drink. Mak Drinjakovic MUST drink. Harun Sudic can't.

Deterministic name matching (no ML) with small-typo tolerance per name part.
Accepts case, diacritics (Drinjaković, Sudić), extra spaces and surname-first order.
"""
import sys
import unicodedata

# (first, max edits, last, max edits, message)
PEOPLE = [
    ("mak", 1, "drinjakovic", 1, "Mak, you MUST drink! 🍺"),
    # Surname exact: 1 edit away are real other surnames (Sulić, Budić, Sadić).
    ("harun", 1, "sudic", 0, "Harun, you can't drink, halal boy! 🧃"),
]
DEFAULT = "You can drink if you want. 🍻"


def tokens(name: str) -> list:
    name = name.replace("đ", "dj").replace("Đ", "Dj")
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    return "".join(c if c.isalpha() else " " for c in name.lower()).split()


def edits(a: str, b: str) -> int:
    """Damerau-Levenshtein (optimal string alignment): swaps count as 1 edit."""
    d = [[i + j if i * j == 0 else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = a[i - 1] != b[j - 1]
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[-1][-1]


def matches(name: str, first: str, fmax: int, last: str, lmax: int) -> bool:
    t = tokens(name)
    if len(t) != 2:
        return False
    return any(edits(f, first) <= fmax and edits(l, last) <= lmax for f, l in (t, t[::-1]))


def verdict(name: str) -> str:
    for first, fmax, last, lmax, msg in PEOPLE:
        if matches(name, first, fmax, last, lmax):
            return msg
    return DEFAULT


if __name__ == "__main__":
    name = " ".join(sys.argv[1:]) or input("Name: ")
    print(verdict(name))
