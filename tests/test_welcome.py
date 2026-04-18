from welcome import welcome


def test_welcome_returns_greeting():
    assert welcome("Ada") == "Welcome, Ada!"
