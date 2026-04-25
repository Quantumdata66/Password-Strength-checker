def suggest_improvements(validation_result):
    suggestions = []

    if not validation_result["has_length"]:
        suggestions.append("Use at least 8 characters.")
    if not validation_result["has_uppercase"]:
        suggestions.append("Include at least one uppercase letter.")
    if not validation_result["has_lowercase"]:
        suggestions.append("Include at least one lowercase letter.")
    if not validation_result["has_digit"]:
        suggestions.append("Include at least one digit.")
    if not validation_result["has_special"]:
        suggestions.append("Include at least one special character.")
    if not validation_result["not_common"]:
        suggestions.append("Your password is too common")

    return suggestions
