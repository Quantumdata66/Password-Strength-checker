from scorer import score_password
from suggester import suggest_improvements
from reporter import print_report
from validator import validate_password

print("Welcome to the password strength checker!")

while True:
    password = input("\nEnter a password to check (or type 'exit' to quit): ")
    
    if password.lower() == 'exit':
        print("Exiting the password strength checker. Goodbye!")
        break
    try:
        validation_result = validate_password(password)
        score = score_password(validation_result)
        suggestions = suggest_improvements(validation_result)
        print_report(password, validation_result, score, suggestions)

    except KeyboardInterrupt:
        print("\n Password check interrupted by user. Exiting.")
    
    except Exception as e:
        print(f"An error occurred: {e}")

    