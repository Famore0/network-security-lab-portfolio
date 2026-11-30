"""Week 3, Section 3: demonstrate salt and pepper using SHA-256."""

import hashlib
import hmac
import secrets


def demo_hash(password, salt=b"", pepper=b""):
    """SHA-256 illustrates the inputs here. Password storage also needs a slow KDF."""
    return hashlib.sha256(salt + password + pepper).hexdigest()


def main():
    password = b"user123password"

    print("1. No salt")
    first_hash = demo_hash(password)
    second_hash = demo_hash(password)
    print("First hash:", first_hash)
    print("Second hash:", second_hash)
    print("Same password produces matching hashes:", first_hash == second_hash)
    print()

    print("2. Different random salts")
    first_salt = secrets.token_bytes(16)
    second_salt = secrets.token_bytes(16)
    first_salted_hash = demo_hash(password, first_salt)
    second_salted_hash = demo_hash(password, second_salt)
    print("First salt:", first_salt.hex())
    print("First salted hash:", first_salted_hash)
    print("Second salt:", second_salt.hex())
    print("Second salted hash:", second_salted_hash)
    print("Hashes match with different salts:", first_salted_hash == second_salted_hash)
    print()

    print("3. Add a secret pepper")
    # One shared pepper for this run, held separately from the mock database record.
    pepper = secrets.token_bytes(32)
    stored_record = {
        "salt": first_salt,
        "hash": demo_hash(password, first_salt, pepper),
    }
    print("Peppered hash:", stored_record["hash"])
    print("Fields in the stored record:", ", ".join(stored_record))

    correct_attempt = demo_hash(password, stored_record["salt"], pepper)
    wrong_password_attempt = demo_hash(b"WrongPassword!", stored_record["salt"], pepper)
    wrong_pepper_attempt = demo_hash(password, stored_record["salt"], secrets.token_bytes(32))
    print("Correct password and pepper verify:", hmac.compare_digest(correct_attempt, stored_record["hash"]))
    print("Wrong password verifies:", hmac.compare_digest(wrong_password_attempt, stored_record["hash"]))
    print("Different pepper verifies:", hmac.compare_digest(wrong_pepper_attempt, stored_record["hash"]))
    print()
    print("The salt is stored with the hash. The pepper is a separate secret.")
    print("This demo generates a temporary pepper in memory for each run.")
    print("SHA-256 demonstrates the principle. Use a slow password-hashing function for storage.")


if __name__ == "__main__":
    main()
