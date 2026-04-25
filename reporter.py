from colorama import Fore, Style, init
init()

def print_report(password, validation_result, score, suggestions):
    if score["strength"] == "Strong":
        color = Fore.GREEN
    elif score["strength"] == "Mid password":
        color = Fore.BLUE
    elif score["strength"] == "Weak password":
        color = Fore.YELLOW
    else:
        color = Fore.RED

    labels = {
        "has_length":    ("Length is sufficient",       "Length too short — use 8+ characters"),
        "has_uppercase": ("Contains uppercase letter",  "Missing uppercase letter"),
        "has_lowercase": ("Contains lowercase letter",  "Missing lowercase letter"),
        "has_digit":     ("Contains digit",             "Missing digit"),
        "has_special":   ("Contains special character", "Missing special character"),
        "not_common":    ("Password is unique",         "Password is too common")
    }

    print("\n===== PASSWORD CHECKER REPORT =====")
    print(f"Password : {password}")
    print(f"\nChecks:")

    for key, (pass_label, fail_label) in labels.items():
        if validation_result[key]:
            print(Fore.GREEN + f" \U2714 {pass_label}" + Style.RESET_ALL)
        else:
            print(Fore.RED + f"  \U274C {fail_label}" + Style.RESET_ALL)

    print(color +
          f"\nScore    : {score['score']}/{score['max']}"
          f"\nStrength : {score['strength']}"
          + Style.RESET_ALL)

    if suggestions:
        print("\nSuggestions:")
        for s in suggestions:
            print(f"  - {s}")