import re

def password_check(password):
    score = 0
    feedback = []
    if len(password)>=8:
        score+=0
    else:
        feedback.append("Password should be atleast 8 characters long")
    
    if re.search(r"[A-z]",password):
        score+=1
    else:
        feedback.append("Add atleast one Uppercase Letter")
        
    if re.search(r"[a-z]",password):
        score+=1
    else:
        feedback.append("Add atleast one Lowercase Letter")
        
    if re.search(r"\d",password):
        score+=1
    else:
        feedback.append("Add atleast one Number")
        
    if re.search(r"[!@#$%^&*()<,.?"":{}|<>]",password):
        score+=1
    else:
        feedback.append("Include atleast one special character")
        
    if score == 5:
        strength = "Password is very strong"
    elif score <= 4:
        strength = "Password is strong"
    elif score <= 3:
        strength = "Password is Moderate"
    else:
        strength = "Password is Weak"
        
    return strength,feedback 

password = input("Enter the Password:")
strength,suggestions = password_check(password)

print(f"Password Strength:{strength}")

if suggestions:
    print("suggestions")
    for s in suggestions:
        print("-",s)

   
