def valid_email(email):
    if "@" not in email:
        return False
    
    if "." not in email:
        return False
    
    if "gmail" not in email:
        return False
    
    return True 

email = input("Enter the Email address:")
if valid_email(email):
    print("Valid email address")
else:
    print("Invalid email address")

