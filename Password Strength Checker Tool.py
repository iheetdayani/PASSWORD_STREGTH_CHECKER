import re

#password strength check condition
#min 8 char,digit,uppercase,lowercase,speacial case
def check_password_strength(password):
    if len(password)<8: #len must be 8 
        return "weak password must be 8 charcter"

    if not any(char.isdigit() for char in password):
        return "weak password must contain a digit"

    if not any(char.isupper() for char in password):
        return "weak password must contain upper-charcter"

    if not any(char.islower() for char in password):
        return "weak password must contain lower-charcter"

    if not re.search(r"[!@#$%^&*().?<>]",password):
        return "Medium password:Must contain speacial charcter"

    return "strong: Your password is secured"

def password_checker():
    print("Welcome to the password strength checker")

    while True:
        password=input("enter your password")

        if password.lower()=="exit":
            print("Thank you for using this tool")
            break

        result=check_password_strength(password)
        print(result)


if __name__=="__main__":
    password_checker()
    
    
