
import os
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30), "IST")

from flask import Flask, render_template, request, jsonify

from config import Config
from database.models import Database


app = Flask(__name__)

# Load application configuration
app.config.from_object(Config)

# Ensure the instance directory exists
os.makedirs(app.instance_path, exist_ok=True)

# Initialize database
database = Database(Config.DATABASE_PATH)
database.initialize()


# Initialize default application settings
if database.get_setting("minimum_password_length") is None:
    database.set_setting("minimum_password_length", 12)


# Synchronize common passwords from the local dataset
try:
    with open(
        Config.COMMON_PASSWORDS_PATH,
        "r",
        encoding="utf-8"
    ) as file:
        common_passwords = [
            line.strip().lower()
            for line in file
            if line.strip()
        ]

    database.replace_common_passwords(common_passwords)

except FileNotFoundError:
    print("Common-password dataset not found.")


@app.route("/")
def index():
    minimum_length = int(
        database.get_setting("minimum_password_length", 12)
    )

    return render_template(
        "index.html",
        minimum_length=minimum_length
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/history/save", methods=["POST"])
def save_history():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request."
        }), 400

    allowed_fields = {"strength", "score", "details"}

    if set(data.keys()) != allowed_fields:
        return jsonify({
            "error": "Invalid analysis data."
        }), 400

    strength = data.get("strength")
    score = data.get("score")
    details = data.get("details")

    if strength not in ["Weak", "Medium", "Strong"]:
        return jsonify({
            "error": "Invalid strength value."
        }), 400

    if type(score) is not int or score not in range(5):
        return jsonify({
            "error": "Invalid score."
        }), 400

    required_details = {
        "length",
        "has_uppercase",
        "has_lowercase",
        "has_number",
        "has_special",
        "is_common",
        "has_repeated_characters"
    }

    if not isinstance(details, dict):
        return jsonify({
            "error": "Invalid analysis details."
        }), 400

    if set(details.keys()) != required_details:
        return jsonify({
            "error": "Incomplete analysis details."
        }), 400

    if (
        type(details["length"]) is not int
        or not 1 <= details["length"] <= 256
    ):
        return jsonify({
            "error": "Invalid password length."
        }), 400

    boolean_fields = required_details - {"length"}

    if any(
        type(details[field]) is not bool
        for field in boolean_fields
    ):
        return jsonify({
            "error": "Invalid analysis details."
        }), 400

    result = {
        "strength": strength,
        "score": score,
        "details": details
    }

    database.save_analysis(result)

    return jsonify({
        "message": "Analysis history saved successfully."
    }), 201


@app.route("/history")
def history():
    history_records = database.get_history()

    for record in history_records:
        timestamp = datetime.fromisoformat(
            record["analyzed_at"]
        )

        ist_timestamp = timestamp.astimezone(IST)

        record["display_time"] = ist_timestamp.strftime(
            "%d %b %Y, %H:%M:%S IST"
        )

    return render_template(
        "history.html",
        history=history_records
    )


@app.route("/setting", methods=["GET", "POST"])
def setting():
    if request.method == "POST":
        minimum_length = request.form.get(
            "minimum_password_length",
            ""
        )

        try:
            minimum_length = int(minimum_length)
        except ValueError:
            return "Invalid password length.", 400

        if not 8 <= minimum_length <= 64:
            return "Password length must be between 8 and 64.", 400

        database.set_setting(
            "minimum_password_length",
            minimum_length
        )

        return render_template(
            "setting.html",
            minimum_length=minimum_length,
            saved=True
        )

    minimum_length = int(
        database.get_setting("minimum_password_length", 12)
    )

    return render_template(
        "setting.html",
        minimum_length=minimum_length,
        saved=False
    )


if __name__ == "__main__":
    app.run(debug=False)
