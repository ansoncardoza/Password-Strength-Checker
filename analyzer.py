
import re
from zxcvbn import zxcvbn

from config import Config


def load_common_passwords():
    """
    Load common passwords from the local password dataset.
    """

    try:
        with open(
            Config.COMMON_PASSWORDS_PATH,
            "r",
            encoding="utf-8"
        ) as file:
            return {
                line.strip().lower()
                for line in file
                if line.strip()
            }

    except FileNotFoundError:
        return set()


COMMON_PASSWORDS = load_common_passwords()


def analyze_password(password):
    """
    Analyze password characteristics and estimate password guessability.

    The password is analyzed in memory only.
    This function does not store or log the raw password.
    """

    if not isinstance(password, str):
        raise TypeError("Password must be a string.")

    if not password:
        return {
            "score": 0,
            "strength": "Weak",
            "feedback": [
                "Enter a password to begin analysis."
            ],
            "details": {},
        }

    # Basic password characteristics
    length = len(password)

    has_uppercase = bool(re.search(r"[A-Z]", password))
    has_lowercase = bool(re.search(r"[a-z]", password))
    has_number = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[^A-Za-z0-9]", password))

    # Password pattern checks
    is_common = password.lower() in COMMON_PASSWORDS

    has_repeated_characters = bool(
        re.search(r"(.)\1{2,}", password)
    )

    # Estimate password guessability using zxcvbn
    result = zxcvbn(password)
    zxcvbn_score = result["score"]

    # Determine overall password strength
    if is_common:
        strength = "Weak"

    elif has_repeated_characters and zxcvbn_score >= 3:
        strength = "Medium"

    else:
        strength_levels = [
            "Weak",
            "Weak",
            "Medium",
            "Strong",
            "Strong"
        ]

        strength = strength_levels[zxcvbn_score]

    # Prepare analysis results
    return {
        "score": zxcvbn_score,
        "strength": strength,
        "feedback": result["feedback"]["suggestions"],
        "details": {
            "length": length,
            "has_uppercase": has_uppercase,
            "has_lowercase": has_lowercase,
            "has_number": has_number,
            "has_special": has_special,
            "is_common": is_common,
            "has_repeated_characters": has_repeated_characters,
            "guessability_score": zxcvbn_score,
        },
    }
