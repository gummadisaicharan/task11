import re

# ---------------- Email Validation ----------------
def validate_email(email):
    """
    Validates email using regex
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True
    return False


# ---------------- Indian Mobile Number Validation ----------------
def validate_mobile(mobile):
    """
    Validates Indian mobile numbers
    Starts with 6-9 and has exactly 10 digits
    """
    pattern = r'^[6-9]\d{9}$'
    if re.match(pattern, mobile):
        return True
    return False


# ---------------- Password Validation ----------------
def validate_password(password):
    """
    Password rules:
    - Minimum 8 characters
    - At least one digit
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one special character
    """
    pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
    if re.match(pattern, password):
        return True
    return False


# ---------------- Main Program ----------------
def main():
    print("=== REGEX DATA VALIDATION ===")

    email = input("Enter Email: ").strip()
    if validate_email(email):
        print("✅ Email is valid")
    else:
        print("❌ Invalid email format")

    mobile = input("Enter Indian Mobile Number: ").strip()
    if validate_mobile(mobile):
        print("✅ Mobile number is valid")
    else:
        print("❌ Invalid mobile number")

    password = input("Enter Password: ").strip()
    if validate_password(password):
        print("✅ Password is strong")
    else:
        print("❌ Password must contain uppercase, lowercase, digit, special character & minimum 8 chars")


if __name__ == "__main__":
    main()
