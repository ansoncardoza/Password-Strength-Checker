
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "password-checker-development-key"
    )

    DATABASE_PATH = os.path.join(
        BASE_DIR,
        "instance",
        "database.db"
    )

    COMMON_PASSWORDS_PATH = os.path.join(
        BASE_DIR,
        "data",
        "common_passwords.txt"
    )

    MAX_CONTENT_LENGTH = 1024 * 1024
