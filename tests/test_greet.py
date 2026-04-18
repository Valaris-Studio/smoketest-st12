from greet import greet


def test_greet_returns_hello_name():
    assert greet("Ada") == "Hello, Ada!"
