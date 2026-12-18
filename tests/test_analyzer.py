
import pytest

from analyzer import analyze_password


def test_empty_password():
    result = analyze_password("")

    assert result["score"] == 0
    assert result["strength"] == "Weak"
    assert result["details"] == {}


def test_common_password_is_weak():
    result = analyze_password("welcome123")

    assert result["strength"] == "Weak"
    assert result["details"]["is_common"] is True


def test_strong_password():
    result = analyze_password("River!Cloud7-Mango#Train")

    assert result["score"] == 4
    assert result["strength"] == "Strong"
    assert result["details"]["is_common"] is False


def test_repeated_characters_are_detected():
    result = analyze_password("Aaaaaaaa111!")

    assert result["details"]["has_repeated_characters"] is True
    assert result["strength"] == "Medium"


def test_password_length():
    result = analyze_password("TestPassword123!")

    assert result["details"]["length"] == 16


def test_non_string_password_raises_type_error():
    with pytest.raises(TypeError):
        analyze_password(123456)
