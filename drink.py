"""Tells only Mak Drinjakovic to drink. Everyone else: no.

Deterministic on purpose: an ML model would have a non-zero error rate.
Accepts case, diacritics (Drinjaković), extra spaces and surname-first order.
"""
import sys
import unicodedata

TARGET = frozenset({"mak", "drinjakovic"})


def normalize(name: str) -> frozenset:
    name = name.replace("đ", "dj").replace("Đ", "Dj")
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    tokens = "".join(c if c.isalpha() else " " for c in name.lower()).split()
    return frozenset(tokens)


def verdict(name: str) -> str:
    return "Drink! 🍺" if normalize(name) == TARGET else "No. You don't drink."


if __name__ == "__main__":
    name = " ".join(sys.argv[1:]) or input("Name: ")
    print(verdict(name))
