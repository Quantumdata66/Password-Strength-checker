import re

COMMON = ["password", "123456", "qwerty", "admin", "letmein", "aaaaa", "abc123", "iloveyou", "welcome", "login", "abc12345"]

def validate_password(password):
     return{
         "has_length": bool(len(password) >= 8),
         "has_uppercase":  bool(re.search(r'[A-Z]', password)),
         "has_lowercase":   bool(re.search(r'[a-z]', password)),  
         "has_digit": bool(re.search(r'\d',password)),
         "has_special":  bool(re.search(r'[!@#$%^&*()]', password)),
         "not_common": bool(password.lower() not in COMMON)


     }
 
       
   
       
  
        
    
        
   
        
