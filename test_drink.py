from drink import verdict

YES = ["Mak Drinjakovic", "Mak Drinjaković", "mak drinjakovic", "  MAK   DRINJAKOVIĆ ",
       "Drinjaković Mak", "Drinjakovic, Mak"]
NO = ["Mak", "Drinjakovic", "Mak Drinjakovic Jr", "Mak Drinjakovicc", "Amar Drinjakovic",
      "Mak Hodzic", "", "Makk Drinjakovic", "Mak Mak Drinjakovic Drinjakovic X"]

def test_yes():
    for n in YES:
        assert verdict(n).startswith("Drink"), n

def test_no():
    for n in NO:
        assert verdict(n).startswith("No"), n
