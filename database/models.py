
import os
import sqlite3
from datetime import datetime, timezone


class Database:

    def __init__(self, database_path):
        self.database_path = database_path

        database_directory = os.path.dirname(database_path)

        if database_directory:
            os.makedirs(database_directory, exist_ok=True)

    def get_connection(self):
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row

        return connection

    def initialize(self):
        """
        Initialize application database tables.
        """

        with self.get_connection() as connection:

            # Password analysis history
            connection.execute("""
                CREATE TABLE IF NOT EXISTS password_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    analyzed_at TEXT NOT NULL,
                    strength TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    password_length INTEGER NOT NULL,
                    has_uppercase INTEGER NOT NULL,
                    has_lowercase INTEGER NOT NULL,
                    has_number INTEGER NOT NULL,
                    has_special INTEGER NOT NULL,
                    is_common INTEGER NOT NULL,
                    has_repeated_characters INTEGER NOT NULL
                )
            """)

            # Common password dataset
            connection.execute("""
                CREATE TABLE IF NOT EXISTS common_passwords (
                    password TEXT PRIMARY KEY
                )
            """)

            # Application settings
            connection.execute("""
                CREATE TABLE IF NOT EXISTS application_settings (
                    setting_key TEXT PRIMARY KEY,
                    setting_value TEXT NOT NULL
                )
            """)

    def replace_common_passwords(self, passwords):
        """
        Synchronize the common-password dataset.
        """

        with self.get_connection() as connection:

            connection.executemany("""
                INSERT OR IGNORE INTO common_passwords (password)
                VALUES (?)
            """, [
                (password.strip().lower(),)
                for password in passwords
                if password.strip()
            ])

    def get_common_passwords(self):
        """
        Retrieve common passwords.
        """

        with self.get_connection() as connection:

            rows = connection.execute("""
                SELECT password
                FROM common_passwords
                ORDER BY password
            """).fetchall()

        return [row["password"] for row in rows]

    def get_setting(self, key, default=None):
        """
        Retrieve an application setting.
        """

        with self.get_connection() as connection:

            row = connection.execute("""
                SELECT setting_value
                FROM application_settings
                WHERE setting_key = ?
            """, (key,)).fetchone()

        return row["setting_value"] if row else default

    def set_setting(self, key, value):
        """
        Create or update an application setting.
        """

        with self.get_connection() as connection:

            connection.execute("""
                INSERT INTO application_settings (
                    setting_key,
                    setting_value
                )
                VALUES (?, ?)
                ON CONFLICT(setting_key)
                DO UPDATE SET setting_value = excluded.setting_value
            """, (key, str(value)))

    def save_analysis(self, result):
        """
        Save non-sensitive analysis metadata only.

        Never save raw user passwords or password hashes.
        """

        details = result["details"]

        with self.get_connection() as connection:

            connection.execute("""
                INSERT INTO password_history (
                    analyzed_at,
                    strength,
                    score,
                    password_length,
                    has_uppercase,
                    has_lowercase,
                    has_number,
                    has_special,
                    is_common,
                    has_repeated_characters
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                datetime.now(timezone.utc).isoformat(),
                result["strength"],
                result["score"],
                details["length"],
                int(details["has_uppercase"]),
                int(details["has_lowercase"]),
                int(details["has_number"]),
                int(details["has_special"]),
                int(details["is_common"]),
                int(details["has_repeated_characters"])
            ))

    def get_history(self):
        """
        Retrieve analysis history.
        """

        with self.get_connection() as connection:

            rows = connection.execute("""
                SELECT *
                FROM password_history
                ORDER BY id DESC
            """).fetchall()

        return [dict(row) for row in rows]
