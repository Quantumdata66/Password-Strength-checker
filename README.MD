# Password Strength Checker

A modular password strength checker built in Python. Validates passwords against security rules, scores them, suggests improvements, and prints a color-coded report to the terminal.

Built as part of a Python learning project covering regex, string methods, functions, modular programming, and colorama.

---

## Features

- Validates passwords against 6 security rules
- Scores passwords out of 6
- Assigns strength levels — Strong, Mid password, Weak password
- Suggests specific improvements for failed rules
- Color-coded terminal output — green for pass, red for fail
- Loop mode — check multiple passwords without restarting
- Detects common passwords

---

## Project Structure

```
password-checker/
│
├── checker.py       # main entry point — runs the full pipeline
├── validator.py     # checks password against 6 security rules
├── scorer.py        # scores password and assigns strength level
├── suggester.py     # generates improvement suggestions
├── reporter.py      # prints color-coded report to terminal
├── requirements.txt # project dependencies
└── README.md        # project documentation
```

---

## How It Works

```
checker.py
    ↓
validator.py         →      scorer.py
checks 6 rules               scores result
returns True/False dict      assigns strength
    ↓                              ↓
suggester.py          →     reporter.py
generates suggestions        prints full report
for failed rules             with colors
```

---

## Validation Rules

| Rule | Condition |
|---|---|
| Length | At least 8 characters |
| Uppercase | At least one uppercase letter |
| Lowercase | At least one lowercase letter |
| Digit | At least one number |
| Special character | At least one of `!@#$%^&*` |
| Not common | Not in list of common passwords |

---

## Strength Levels

| Strength | Score |
|---|---|
| Strong | 6/6 |
| Mid password | 4-5/6 |
| Weak password | 2-3/6 |
| You aren't even trying | Below 2/6 |

---

## Sample Output

```
===== PASSWORD CHECKER REPORT =====
Password : Adedotun23@

Checks:
  ✔ Length is sufficient
  ✔ Contains uppercase letter
  ✔ Contains lowercase letter
  ✔ Contains digit
  ✔ Contains special character
  ✔ Password is unique

Score    : 6/6
Strength : Strong
```

```
===== PASSWORD CHECKER REPORT =====
Password : admin

Checks:
  ✘ Length too short — use 8+ characters
  ✘ Missing uppercase letter
  ✔ Contains lowercase letter
  ✘ Missing digit
  ✘ Missing special character
  ✘ Password is too common

Score    : 1/6
Strength : you aren't even trying

Suggestions:
  - Use at least 8 characters.
  - Include at least one uppercase letter.
  - Include at least one digit.
  - Include at least one special character.
  - Your password is too common
```

---

## Installation

**1. Clone the repository:**
```
git clone https://github.com/QUANTUMDATA66/password-checker.git
cd password-checker
```

**2. Install dependencies:**
```
pip install -r requirements.txt
```

---

## Usage

```
python checker.py
```

Type `exit` to quit the checker.

---

## Dependencies

```
colorama==0.4.6
```

---

## Future Improvements

- Expand common passwords list with a full dictionary file
- Add password generation feature — generate strong passwords automatically
- Add entropy calculation for more precise strength scoring
- Build a Flask web interface
- Add support for checking passwords against known data breach databases

---

## Author

Built by [ABDULAZEEZ NURUDEEN ADEDOTUN] — learning Python through practical cybersecurity projects.