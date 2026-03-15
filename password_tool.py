import random
import string

def check_password_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(char.isupper() for char in password):
        strength += 1
    if any(char.isdigit() for char in password):
        strength += 1
    if any(char in string.punctuation for char in password):
        strength += 1

    if strength <= 1:
        return "Weak"
    elif strength <= 3:
        return "Medium"
    else:
        return "Strong"

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("1. Check Password Strength")
print("2. Generate Strong Password")

choice = input("Choose option: ")

if choice == "1":
    pwd = input("Enter password: ")
    print("Password Strength:", check_password_strength(pwd))

elif choice == "2":
    print("Generated Password:", generate_password())
