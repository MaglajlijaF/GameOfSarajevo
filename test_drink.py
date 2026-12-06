from drink import verdict

MAK = ["Mak Drinjakovic", "Mak Drinjaković", "mak drinjakovic", "  MAK   DRINJAKOVIĆ ",
       "Drinjaković Mak", "Drinjakovic, Mak",
       "Mak Drinjakovicc", "Mak Drinjakovič", "Mak Drijnakovic", "Mak Drinakovic",
       "Makk Drinjakovic", "Mal Drinjakovic"]
HARUN = ["Harun Sudic", "Harun Sudić", "HARUN SUDIC", "Sudić, Harun", "Haurn Sudic", "Harn Sudic"]
EVERYONE = ["Mak", "Drinjakovic", "Mak Drinjakovic Jr", "Amar Drinjakovic", "Mak Hodzic", "",
            "Mirza Drinjakovic", "Mak Drinkovic", "Faris Maglajlija", "Mak Drnjakvic",
            "Harun", "Harun Sulic", "Harun Sudicc", "Amar Sudic", "Harun Drinjakovic"]

def test_mak_must_drink():
    for n in MAK:
        assert "MUST" in verdict(n), n

def test_harun_cant_drink():
    for n in HARUN:
        assert "halal boy" in verdict(n), n

def test_everyone_else_can_drink():
    for n in EVERYONE:
        assert "can drink if you want" in verdict(n), n
