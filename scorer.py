def score_password(validation_results):
     score = sum(validation_results.values())

     if score == 6:
        strength = "Strong"
     elif score >= 4:
        strength = "Mid password"
     elif score >= 2:
        strength = "Weak password"
     else:
        strength = "you aren't even trying"

     return {
               "score": score,
               "max": 6,
                "strength": strength
          }

