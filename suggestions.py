
import re


def has_sequential_pattern(password):
    """
    Detect simple ascending or descending
    sequences of three or more characters.
    """

    password = password.lower()

    for i in range(len(password) - 2):
        first = ord(password[i])
        second = ord(password[i + 1])
        third = ord(password[i + 2])

        if (
            second - first == 1
            and third - second == 1
        ):
            return True

        if (
            first - second == 1
            and second - third == 1
        ):
            return True

    return False


def generate_suggestions(password, analysis_result):
    """
    Generate password improvement suggestions
    using the password analysis results.

    Suggestions are generated in memory only.
    The password is not stored or logged.
    """

    suggestions = []

    if not password:
        return ["Enter a password to begin analysis."]

    details = analysis_result.get("details", {})

    # Check password length
    if details.get("length", len(password)) < 12:
        suggestions.append(
            "Use a longer password or passphrase "
            "with at least 12 characters."
        )

    # Check common passwords
    if details.get("is_common", False):
        suggestions.append(
            "Avoid commonly used passwords. "
            "Choose a unique password."
        )

    # Check sequential patterns
    if has_sequential_pattern(password):
        suggestions.append(
            "Avoid predictable sequences of "
            "numbers or letters."
        )

    # Check repeated characters
    if details.get("has_repeated_characters", False):
        suggestions.append(
            "Avoid predictable repetitions "
            "of the same character."
        )

    # Check guessability resistance
    if analysis_result.get("score", 0) <= 1:
        suggestions.append(
            "Choose a longer and less predictable "
            "password to improve guessability resistance."
        )

    # Include feedback from zxcvbn
    existing_feedback = analysis_result.get("feedback", [])

    for feedback in existing_feedback:
        if feedback and feedback not in suggestions:
            suggestions.append(feedback)

    # Provide positive feedback when no issues are detected
    if not suggestions:
        suggestions.append(
            "No major weaknesses were detected. "
            "Continue using unique passwords for different accounts."
        )

    return suggestions
