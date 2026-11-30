"""Week 3, Section 5: dictionary guessing against local dummy hashes."""

import hashlib
from time import perf_counter


WORDS = [
    "password", "123456", "qwerty", "letmein",
    "admin", "welcome", "password123", "football",
]


def digest(password, algorithm):
    return hashlib.new(algorithm, password.encode("utf-8")).hexdigest()


def dictionary_attack(target_hash, algorithm, candidates):
    start = perf_counter()
    attempts = 0
    match = None
    for candidate in candidates:
        attempts += 1
        if digest(candidate, algorithm) == target_hash:
            match = candidate
            break
    elapsed_ms = (perf_counter() - start) * 1000
    return match, attempts, elapsed_ms


def main():
    print("Section 5 - Dictionary attack on dummy hashes")
    print("Word list size:", len(WORDS))
    print("All hashes are generated locally for this demonstration.")

    for algorithm in ("md5", "sha256"):
        for dummy_password in ("letmein", "Maple!River83"):
            target = digest(dummy_password, algorithm)
            match, attempts, elapsed_ms = dictionary_attack(target, algorithm, WORDS)
            print(f"\nAlgorithm: {algorithm.upper()}")
            print("Target hash:", target)
            print("Recovered password:", match if match is not None else "Not found")
            print("Guesses tried:", attempts)
            print(f"Time: {elapsed_ms:.6f} ms")

    print("\nA password absent from this list is not necessarily secure.")
    print("These tiny, single-run timings are illustrative, not a benchmark.")
    print("Fast unsalted hashes allow cheap offline guesses. Use a salted, slow password hash for storage.")


if __name__ == "__main__":
    main()
