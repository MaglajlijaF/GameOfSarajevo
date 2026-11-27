from drink import is_mak, verdict

MAK = ["Mak Drinjakovic", "Mak Drinjaković", "mak drinjakovic", "  MAK   DRINJAKOVIĆ ",
       "Drinjaković Mak", "Drinjakovic, Mak",
       # small typos
       "Mak Drinjakovicc", "Mak Drinjakovič", "Mak Drijnakovic", "Mak Drinakovic",
       "Makk Drinjakovic", "Mal Drinjakovic"]
NOT_MAK = ["Mak", "Drinjakovic", "Mak Drinjakovic Jr", "Amar Drinjakovic",
           "Mak Hodzic", "", "Mirza Drinjakovic", "Mak Drinkovic", "Faris Maglajlija", "Mak Drnjakvic"]

def test_mak_must_drink():
    for n in MAK:
        assert is_mak(n), n
        assert "MUST" in verdict(n)

def test_everyone_else_can_drink():
    for n in NOT_MAK:
        assert not is_mak(n), n
        assert "can drink" in verdict(n)
