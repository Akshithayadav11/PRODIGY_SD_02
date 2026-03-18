import re

password = input("Enter your password: ")

strength = 0

# Check length
if len(password) >= 8:
    strength += 1

# Check uppercase letters
if re.search("[A-Z]", password):
    strength += 1

# Check lowercase letters
if re.search("[a-z]", password):
    strength += 1

# Check numbers
if re.search("[0-9]", password):
    strength += 1

# Check special characters
if re.search("[@#$%^&*!]", password):
    strength += 1

# Display result
if strength <= 2:
    print("Weak Password")
elif strength == 3 or strength == 4:
    print("Medium Password")
else:
    print("Strong Password")