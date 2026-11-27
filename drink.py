"""Everyone may drink. Mak Drinjakovic MUST drink.

Deterministic name matching (no ML) with small-typo tolerance:
first name within 1 edit of "mak", surname within 1 edit of "drinjakovic".
Accepts case, diacritics (Drinjaković), extra spaces and surname-first order.
"""
import sys
import unicodedata

FIRST, LAST = "mak", "drinjakovic"
FIRST_MAX, LAST_MAX = 1, 1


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


def is_mak(name: str) -> bool:
    t = tokens(name)
    if len(t) != 2:
        return False
    for f, l in (t, t[::-1]):
        if edits(f, FIRST) <= FIRST_MAX and edits(l, LAST) <= LAST_MAX:
            return True
    return False


def verdict(name: str) -> str:
    if is_mak(name):
        return "Mak, you MUST drink! 🍺"
    return "You can drink if you want. 🍻"


if __name__ == "__main__":
    name = " ".join(sys.argv[1:]) or input("Name: ")
    print(verdict(name))
