print("Password Checker Started!")
password = input("Enter your password :")
score = 0
if len(password) >= 8:
    score += 1
if any(char.isupper() for char in password):
    score +=1
if any(char.islower() for char in password):
     score += 1
if any(char.isdigit() for char in password):
     score += 1
if any(not char.isalnum() for char in password):
     score += 1
print("\nPassword Strength")
if score <= 2:
     print("Weak Password")
     print("Suggestion:Use uppercase,lowercase,numbers and special characters.")
elif score <= 4:
    print("Medium Password")
    print("Suggestion:Improve your password by meeting all secutity condition.")
else:
    print("Strong Password")
    print("Your password meets all 5 security conditions.")
                    
