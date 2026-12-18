
const passwordInput = document.getElementById("password");
const togglePassword = document.getElementById("togglePassword");
const analyzeButton = document.getElementById("analyzeButton");

const resultSection = document.getElementById("result");
const strengthText = document.getElementById("strength");
const strengthBar = document.getElementById("strengthBar");
const scoreText = document.getElementById("score");
const detailsList = document.getElementById("details");
const feedbackList = document.getElementById("feedback");
const suggestionsList = document.getElementById("suggestions");

// Store the latest analysis metadata temporarily.
let lastAnalysis = null;

// Load the common-password dataset.
let commonPasswords = new Set();

const commonPasswordsPromise = fetch(
    "/static/data/common_passwords.txt"
)
    .then(response => {
        if (!response.ok) {
            throw new Error("Could not load the common-password dataset.");
        }

        return response.text();
    })
    .then(text => {
        commonPasswords = new Set(
            text.split(/\r?\n/)
                .map(password => password.trim().toLowerCase())
                .filter(Boolean)
        );
    });

// Show or hide password.
togglePassword.addEventListener("click", function () {
    if (passwordInput.type === "password") {
        passwordInput.type = "text";
        togglePassword.textContent = "Hide";
    } else {
        passwordInput.type = "password";
        togglePassword.textContent = "Show";
    }
});

// Analyze automatically while typing.
passwordInput.addEventListener("input", analyzePasswordInput);

// Analyze button and save metadata to history.
analyzeButton.addEventListener("click", analyzeAndSaveHistory);


// Detect simple ascending or descending sequences.
function hasSequentialPattern(password) {
    const value = password.toLowerCase();

    for (let i = 0; i < value.length - 2; i++) {
        const first = value.charCodeAt(i);
        const second = value.charCodeAt(i + 1);
        const third = value.charCodeAt(i + 2);

        if (
            second - first === 1 &&
            third - second === 1
        ) {
            return true;
        }

        if (
            first - second === 1 &&
            second - third === 1
        ) {
            return true;
        }
    }

    return false;
}


// Analyze password locally in the browser.
async function analyzePasswordInput() {
    const password = passwordInput.value;

    if (!password) {
        clearResults();
        return;
    }

    try {
        await commonPasswordsPromise;

        if (typeof zxcvbn !== "function") {
            throw new Error("The password analysis library could not be loaded.");
        }

        const result = zxcvbn(password);

        const details = {
            length: [...password].length,
            has_uppercase: /[A-Z]/.test(password),
            has_lowercase: /[a-z]/.test(password),
            has_number: /\d/.test(password),
            has_special: /[^A-Za-z0-9]/.test(password),
            is_common: commonPasswords.has(password.toLowerCase()),
            has_repeated_characters: /(.)\1{2,}/u.test(password)
        };

        let strength;

        if (details.is_common) {
            strength = "Weak";
        } else if (
            details.has_repeated_characters &&
            result.score >= 3
        ) {
            strength = "Medium";
        } else {
            strength = [
                "Weak",
                "Weak",
                "Medium",
                "Strong",
                "Strong"
            ][result.score];
        }

        const analysis = {
            score: result.score,
            strength: strength,
            details: details,
            feedback: result.feedback.suggestions || []
        };

        analysis.suggestions = generateSuggestions(
            password,
            analysis
        );

        lastAnalysis = {
            strength: analysis.strength,
            score: analysis.score,
            details: analysis.details
        };

        displayResults(analysis);

    } catch (error) {
        lastAnalysis = null;
        clearResults();
        alert(error.message);
    }
}


// Generate dynamic improvement suggestions.
function generateSuggestions(password, analysis) {
    const suggestions = [];
    const details = analysis.details;

    const minimumLength = window.APP_SETTINGS?.minimumLength || 12;

    if (details.length < minimumLength) {
        suggestions.push(
            `Use a longer password or passphrase with at least ${minimumLength} characters.`
        );
    }

    if (details.is_common) {
        suggestions.push(
            "Avoid commonly used passwords. Choose a unique password."
        );
    }

    if (hasSequentialPattern(password)) {
        suggestions.push(
            "Avoid predictable sequences of numbers or letters."
        );
    }

    if (details.has_repeated_characters) {
        suggestions.push(
            "Avoid predictable repetitions of the same character."
        );
    }

    if (analysis.score <= 1) {
        suggestions.push(
            "Choose a longer and less predictable password to improve guessability resistance."
        );
    }

    analysis.feedback.forEach(feedback => {
        if (feedback && !suggestions.includes(feedback)) {
            suggestions.push(feedback);
        }
    });

    if (suggestions.length === 0) {
        suggestions.push(
            "No major weaknesses were detected. Continue using unique passwords for different accounts."
        );
    }

    return suggestions;
}


// Analyze and save metadata to history.
async function analyzeAndSaveHistory() {
    await analyzePasswordInput();

    if (!lastAnalysis) {
        return;
    }

    try {
        const response = await fetch("/history/save", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(lastAnalysis)
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(
                errorData.error || "Could not save analysis history."
            );
        }

        alert("Analysis saved to history successfully.");

    } catch (error) {
        alert(error.message);
    }
}


// Display analysis results.
function displayResults(data) {
    resultSection.hidden = false;

    strengthText.textContent = data.strength;
    scoreText.textContent = data.score;

    const colors = {
        Weak: "#dc3545",
        Medium: "#ffc107",
        Strong: "#198754"
    };

    strengthBar.style.width = `${(data.score / 4) * 100}%`;
    strengthBar.style.backgroundColor = colors[data.strength];
    strengthBar.setAttribute("aria-valuenow", data.score);

    detailsList.replaceChildren();

    const labels = {
        length: `Password length: ${data.details.length} characters`,
        has_uppercase: `Uppercase letters: ${data.details.has_uppercase ? "Yes" : "No"}`,
        has_lowercase: `Lowercase letters: ${data.details.has_lowercase ? "Yes" : "No"}`,
        has_number: `Numbers: ${data.details.has_number ? "Yes" : "No"}`,
        has_special: `Special characters: ${data.details.has_special ? "Yes" : "No"}`,
        is_common: `Common password: ${data.details.is_common ? "Yes" : "No"}`,
        has_repeated_characters: `Repeated characters: ${data.details.has_repeated_characters ? "Yes" : "No"}`
    };

    Object.values(labels).forEach(label => {
        const item = document.createElement("li");
        item.textContent = label;
        detailsList.appendChild(item);
    });

    suggestionsList.replaceChildren();

    data.suggestions.forEach(suggestion => {
        const item = document.createElement("li");
        item.textContent = suggestion;
        suggestionsList.appendChild(item);
    });

    feedbackList.replaceChildren();

    if (data.feedback.length === 0) {
        const item = document.createElement("li");
        item.textContent = "No additional feedback from the guessability estimator.";
        feedbackList.appendChild(item);
    } else {
        data.feedback.forEach(feedback => {
            const item = document.createElement("li");
            item.textContent = feedback;
            feedbackList.appendChild(item);
        });
    }
}


// Clear previous results.
function clearResults() {
    lastAnalysis = null;

    resultSection.hidden = true;

    strengthText.textContent = "";
    scoreText.textContent = "";

    strengthBar.style.width = "0%";
    strengthBar.setAttribute("aria-valuenow", 0);

    detailsList.replaceChildren();
    feedbackList.replaceChildren();
    suggestionsList.replaceChildren();
}
