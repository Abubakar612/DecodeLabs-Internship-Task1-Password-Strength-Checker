import string

common_passwords = ["123456", "password", "admin", "qwerty", "abc123", "111111"]

password = input("Enter your password: ")

has_upper = any(ch.isupper() for ch in password)
has_lower = any(ch.islower() for ch in password)
has_digit = any(ch.isdigit() for ch in password)
has_symbol = any(ch in string.punctuation for ch in password)

score = 0

if len(password) >= 8:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_symbol:
    score += 1

print("\nPassword Analysis:")
print("Length 8 or more:", "Yes" if len(password) >= 8 else "No")
print("Uppercase letter:", "Yes" if has_upper else "No")
print("Lowercase letter:", "Yes" if has_lower else "No")
print("Number:", "Yes" if has_digit else "No")
print("Symbol:", "Yes" if has_symbol else "No")

if password.lower() in common_passwords:
    print("\nPassword Strength: Very Weak")
    print("Reason: This is a common password.")
elif score <= 2:
    print("\nPassword Strength: Weak")
elif score == 3 or score == 4:
    print("\nPassword Strength: Medium")
else:
    print("\nPassword Strength: Strong")