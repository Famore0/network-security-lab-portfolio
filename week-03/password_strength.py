"""Week 3, Section 1: a simple password meter for the worksheet's ASCII examples."""

import math
import string


COMMON_PASSWORDS = {"password", "password123", "123456", "qwerty", "letmein", "admin"}


def analyse_password(password):
    """Return the lab score and a character-pool estimate, with basic feedback."""
    checks = {
        "at least 8 characters": len(password) >= 8,
        "at least 12 characters": len(password) >= 12,
        "lowercase letters": any(char in string.ascii_lowercase for char in password),
        "uppercase letters": any(char in string.ascii_uppercase for char in password),
        "digits": any(char in string.digits for char in password),
        "special symbols": any(char in string.punctuation for char in password),
    }
    score = sum(checks.values())
    is_common = password.casefold() in COMMON_PASSWORDS

    if is_common or len(password) < 8 or score < 3:
        rating = "Weak"
    elif score < 5:
        rating = "Moderate"
    else:
        rating = "Strong"

    pool_size = 0
    for characters in [string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation]:
        if any(char in characters for char in password):
            pool_size += len(characters)

    entropy = 0.0
    if pool_size:
        entropy = len(password) * math.log2(pool_size)

    return {
        "score": score,
        "rating": rating,
        "common": is_common,
        "estimated_entropy": entropy,
        "missing_checks": [name for name, passed in checks.items() if not passed],
    }


def main():
    examples = ["password", "Pass123", "MyP@ssw0rd", "CorrectHorseBatteryStaple"]
    for password in examples:
        result = analyse_password(password)
        print(f"Password: {password!r}")
        print(f"Score: {result['score']}/6 | Rating: {result['rating']}")
        print(f"Common password detected: {result['common']}")
        print(f"Estimated entropy: {result['estimated_entropy']:.1f} bits")
        print("Missing checks:", ", ".join(result["missing_checks"]) or "None")
        print()

    print("The entropy estimate assumes independent random choices from the character pool.")
    print("This simple meter does not recognise dictionary combinations or keyboard patterns.")


if __name__ == "__main__":
    main()
