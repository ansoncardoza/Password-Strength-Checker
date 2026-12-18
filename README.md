# Password Strength Checker

A Python Flask-based web application that evaluates password strength using character-pattern analysis, common-password detection, and the zxcvbn password guessability estimator.

The application classifies passwords as **Weak, Medium, or Strong** and provides dynamic feedback to help users understand password weaknesses and improve password security.

## Features

- **Password Strength Classification:** Categorizes passwords as Weak, Medium, or Strong.
- **Character Composition Analysis:** Checks uppercase letters, lowercase letters, numbers, and special characters.
- **Common Password Detection:** Identifies passwords present in a locally maintained sample password dataset.
- **Repeated Character Detection:** Identifies repeated-character patterns.
- **Sequential Pattern Detection:** Detects simple ascending and descending character sequences.
- **Guessability Estimation:** Uses the zxcvbn library to estimate password guessability with a score from 0 to 4.
- **Dynamic Password Suggestions:** Generates improvement recommendations based on detected weaknesses and analysis results.
- **Configurable Minimum Password Length:** Allows users to configure the recommended minimum password length between 8 and 64 characters.
- **Analysis History:** Stores non-sensitive analysis metadata in an SQLite database.
- **Privacy-Focused Analysis:** Performs password analysis in the browser without transmitting raw passwords to the Flask backend.
- **Show/Hide Password:** Allows users to toggle password visibility.
- **Responsive Interface:** Provides Home, About, History, and Settings pages.
- **IST Timestamps:** Displays analysis history timestamps in Indian Standard Time using a 24-hour format.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Application logic |
| Flask | Web application framework |
| SQLite | Analysis history and application settings |
| zxcvbn | Password guessability estimation |
| HTML5 | Web page structure |
| CSS3 | Application styling |
| JavaScript | Frontend password analysis and interactions |
| Bootstrap 5 | Responsive interface |
| Pytest | Automated testing |
| Git and GitHub | Version control and source code hosting |

## Project Structure

```text
Password Strength Checker/
│
├── analyzer.py
├── app.py
├── config.py
├── suggestions.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── common_passwords.txt
│
├── database/
│   ├── __init__.py
│   └── models.py
│
├── instance/
│   └── database.db
│
├── Screenshots/
│   ├── 01-Home-Page.png
│   ├── 02-Weak-Password.png
│   └── 03-Strong-Password.png
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── data/
│   │   └── common_passwords.txt
│   │
│   └── js/
│       └── script.js
│
├── templates/
│   ├── index.html
│   ├── about.html
│   ├── history.html
│   └── setting.html
│
└── tests/
    ├── test_analyzer.py
    ├── test_password_checker.py
    └── test_patterns.py
```

**Note:** The SQLite database is generated locally when the application runs. The `instance/` directory and database files are excluded from GitHub through `.gitignore`.

## Password Analysis Algorithm

The application combines password characteristics, pattern detection, common-password checks, and zxcvbn-based guessability estimation.

### Analysis Process

1. **Password Length Analysis:** Calculates the number of characters in the password.
2. **Character Composition Analysis:** Checks for uppercase letters, lowercase letters, numbers, and special characters.
3. **Common Password Detection:** Compares the password against a locally maintained common-password dataset.
4. **Repeated Character Detection:** Identifies three or more consecutive occurrences of the same character.
5. **Sequential Pattern Detection:** Checks for simple ascending or descending character sequences.
6. **Guessability Estimation:** Uses zxcvbn to estimate password guessability and generate a score from 0 to 4.
7. **Strength Classification:** Maps the zxcvbn score to Weak, Medium, or Strong, applying additional rules for common passwords and repeated characters.
8. **Improvement Recommendations:** Generates suggestions based on password characteristics, detected patterns, zxcvbn feedback, and the configured minimum password length.

### Strength Classification

| zxcvbn Score | Application Classification |
|---|---|
| 0 | Weak |
| 1 | Weak |
| 2 | Medium |
| 3 | Strong |
| 4 | Strong |

Additional classification rules:

- Passwords found in the common-password dataset are classified as Weak.
- A password with repeated-character patterns and a zxcvbn score of 3 or 4 is classified as Medium.
- Other passwords follow the score-based classification.

The score is an estimate of password guessability and does not guarantee password security.

## Installation and Setup

### Prerequisites

- Python 3.12 or compatible Python 3 version.
- Git.
- A modern web browser.
- Internet connection for external CDN resources.

### 1. Clone the Repository

```bash
git clone https://github.com/ansoncardoza/Password-Strength-Checker.git
```

### 2. Navigate to the Project Folder

```bash
cd Password-Strength-Checker
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Running Automated Tests

Execute the following command from the project directory:

```bash
python -m pytest -v
```

### Test Cases

The project includes 17 automated tests across three test files.

| Test File | Test Coverage |
|---|---|
| test_analyzer.py | Empty password handling, common password detection, strong password analysis, repeated characters, password length, invalid input type |
| test_password_checker.py | Analysis result structure, valid score range, strength classification, feedback format, complete password details |
| test_patterns.py | Uppercase detection, lowercase detection, number detection, special character detection, repeated character detection, absence of repeated characters |

### Latest Verified Test Results

**17 automated tests passed, 0 failed.**

```text
17 passed in 0.08s
```

## Privacy and Security Considerations

- Password analysis is performed locally in the user's browser using JavaScript.
- Raw passwords are not transmitted to the Flask backend.
- Password hashes are not stored in the application database.
- The history feature stores only non-sensitive analysis metadata, such as strength classification, score, password length, and character composition indicators.
- The backend validates incoming history data and accepts only the expected metadata fields.
- The application does not send passwords to external password-checking services.
- The common-password dataset is maintained locally within the project.

**Important:** The JavaScript zxcvbn library is loaded through a CDN. The browser retrieves the library, but the password itself is not sent to the CDN.

## Limitations

- **Limited Common Password Dataset:** The included dataset contains a small sample of common passwords and is not a comprehensive password dictionary.
- **Estimated Strength:** The zxcvbn score estimates password guessability and does not guarantee that a password is secure.
- **Heuristic Classification:** Weak, Medium, and Strong labels use application-specific rules and are not universal security standards.
- **No Breached Password Database Integration:** The application does not check passwords against live databases of compromised credentials.
- **External Library Dependency:** An internet connection is required to retrieve the JavaScript zxcvbn library and external frontend resources from their CDNs.
- **Educational Scope:** The application is intended for educational and cybersecurity learning purposes, not as a complete enterprise authentication security solution.
- **No Multi-Factor Authentication:** The application evaluates password characteristics but does not implement authentication or multi-factor authentication.

## Future Improvements

- Expand the common-password dataset.
- Introduce additional password-pattern detection techniques.
- Improve password feedback and recommendations.
- Add more automated tests, including application route and input-validation tests.
- Improve the analysis history interface.
- Explore integration with privacy-preserving compromised-password checking services.
- Improve accessibility and user interface responsiveness.

## Disclaimer

This project was developed for educational purposes and cybersecurity skill development. It demonstrates password analysis concepts, basic web application development, database integration, and automated testing.

Password strength estimates should not be treated as proof of security. Users should use unique passwords, a reputable password manager, and multi-factor authentication wherever available.

Do not enter passwords currently used for important personal or professional accounts.