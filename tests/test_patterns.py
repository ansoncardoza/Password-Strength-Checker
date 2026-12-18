
from analyzer import analyze_password


def test_uppercase_detection():
    result = analyze_password("HELLO123!")

    assert result["details"]["has_uppercase"] is True


def test_lowercase_detection():
    result = analyze_password("hello123!")

    assert result["details"]["has_lowercase"] is True


def test_number_detection():
    result = analyze_password("HelloWorld123")

    assert result["details"]["has_number"] is True


def test_special_character_detection():
    result = analyze_password("HelloWorld123!")

    assert result["details"]["has_special"] is True


def test_repeated_character_detection():
    result = analyze_password("Aaaaaaaa123!")

    assert result["details"]["has_repeated_characters"] is True


def test_no_repeated_characters():
    result = analyze_password("River!Cloud7-Mango")

    assert result["details"]["has_repeated_characters"] is False
