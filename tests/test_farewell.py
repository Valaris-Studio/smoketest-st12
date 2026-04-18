from src.farewell import farewell


def test_farewell_ada():
    assert farewell("Ada") == "Goodbye, Ada."
