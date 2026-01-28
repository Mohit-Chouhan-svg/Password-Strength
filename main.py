import re

# List of passwords to test
passwords = ["abc", "123456", "Pass@123", "Admin"]

def validate_password(pwd):
    # Rule 1: Minimum length 8
    if len(pwd) < 8:
        return False, "Too short"

    # Rule 2: At least one number
    if not re.search(r"\d", pwd):
        return False, "No number included"

    # Rule 3: At least one special character
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", pwd):
        return False, "No special character included"

    return True, "Strong password"


print("🔐 Password Strength Report\n")

for pwd in passwords:
    is_valid, message = validate_password(pwd)
    status = "PASS ✅" if is_valid else "FAIL ❌"
    print(f"Password: {pwd:10} | {status} | {message}")
