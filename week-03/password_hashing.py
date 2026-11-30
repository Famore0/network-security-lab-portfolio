"""Week 3, Section 2: compare fast hashes with bcrypt password hashing."""

import hashlib
import time

import bcrypt


def main():
    password = b"MyP@ssw0rd"
    print("Example password:", password.decode())
    print("bcrypt library version:", bcrypt.__version__)
    print()

    for name, hash_function in [("MD5", hashlib.md5), ("SHA-256", hashlib.sha256)]:
        started = time.perf_counter()
        password_hash = hash_function(password).hexdigest()
        elapsed_ms = (time.perf_counter() - started) * 1000
        print(name)
        print("Hash:", password_hash)
        print(f"Time: {elapsed_ms:.6f} ms")
        print()

    salt = bcrypt.gensalt(rounds=12)
    started = time.perf_counter()
    bcrypt_hash = bcrypt.hashpw(password, salt)
    elapsed_ms = (time.perf_counter() - started) * 1000
    print("bcrypt (work factor 12)")
    print("Hash:", bcrypt_hash.decode())
    print(f"Time: {elapsed_ms:.6f} ms")
    print("Correct password accepted:", bcrypt.checkpw(password, bcrypt_hash))
    print("Wrong password accepted:", bcrypt.checkpw(b"WrongPassword!", bcrypt_hash))
    print()
    print("These are single-run timings and will vary between computers and runs.")


if __name__ == "__main__":
    main()
