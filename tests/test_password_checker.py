
import pytest

from analyzer import analyze_password


def test_analysis_returns_expected_structure():
    result = analyze_password("Secure!River2026")

    assert "score" in result
    assert "strength" in result
    assert "feedback" in result
    assert "details" in result


def test_score_is_within_valid_range():
    result = analyze_password("Secure!River2026")

    assert 0 <= result["score"] <= 4


def test_strength_has_valid_value():
    result = analyze_password("Secure!River2026")

    assert result["strength"] in ["Weak", "Medium", "Strong"]


def test_feedback_is_a_list():
    result = analyze_password("Secure!River2026")

    assert isinstance(result["feedback"], list)


def test_password_details_are_complete():
    result = analyze_password("Secure!River2026")

    expected_fields = [
        "length",
        "has_uppercase",
        "has_lowercase",
        "has_number",
        "has_special",
        "is_common",
        "has_repeated_characters",
        "guessability_score",
    ]

    for field in expected_fields:
        assert field in result["details"]
