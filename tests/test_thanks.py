from src.thanks import thanks


def test_thanks_ada():
    assert thanks("Ada") == "Thanks, Ada!"
