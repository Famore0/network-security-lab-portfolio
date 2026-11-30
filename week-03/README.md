# Week 3 - Authentication and Access Control

## Running the exercises

These exercises use Python 3.13 on Windows. From this folder in PowerShell:

```powershell
python3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe password_strength.py
.\.venv\Scripts\python.exe password_hashing.py
.\.venv\Scripts\python.exe salt_and_pepper.py
.\.venv\Scripts\python.exe totp_demo.py
.\.venv\Scripts\python.exe dictionary_attack.py
.\.venv\Scripts\python.exe auth_system.py
```

The TOTP exercises generate separate QR images to scan with an authenticator app. For `auth_system.py`, use the new "NSS Integrated Login" entry and the dummy password `LabDemo!2026`. All passwords in these exercises are demonstration values, the evidence folder(evidence/) contains my terminal results.

## Section 1 - Password strength analysis

I ran `password_strength.py` using Python 3.13 on Windows. The script awards points for reaching 8 and 12 characters and for including lowercase letters, uppercase letters, digits and symbols. It also checks a small common-password list and estimates entropy using `length * log2(pool_size)`.

The file (evidence/password-strength.txt) records the four examples.

- `password` scored 2/6 and was detected in the common-password list.
- `Pass123` scored 3/6 and was rated weak because it is only seven characters long.
- `MyP@ssw0rd` scored 5/6 and received the meter's strong rating.
- `CorrectHorseBatteryStaple` scored 4/6 and had the highest character-pool entropy estimate.

The meter gives `MyP@ssw0rd` more points than `Pass123` because it is longer and includes symbols. Its rating is a simple heuristic. It misses predictable substitutions, dictionary combinations and keyboard patterns. The entropy calculation assumes independently chosen random characters, so the printed values can overestimate the difficulty of guessing human-created passwords.


## Section 2 - Password hashing

I ran `password_hashing.py` inside a Python 3.13 virtual environment with bcrypt 5.0.0. It hashes the same example password with MD5, SHA-256 and bcrypt, then checks a correct and incorrect password against the bcrypt result.

The (evidence/password-hashing.txt) records MD5 at 0.027300 ms, SHA-256 at 0.017800 ms and bcrypt at 162.420400 ms with work factor 12. The correct password returned `True`, and the incorrect password returned `False`. These are single-run observations, and timings vary with hardware, system load and measurement overhead.

Fast hashes allow an attacker to make many guesses quickly after obtaining password hashes. Bcrypt deliberately increases the cost per guess through its adjustable work factor. Its output begins with `$2b$12$`, identifying the format and cost, and includes the salt and password hash. Verification uses `bcrypt.checkpw` to check an attempted password against that stored value.


## Section 3 - Salt and pepper

I ran `salt_and_pepper.py` and recorded the [output](evidence/salt-and-pepper.txt). Hashing `user123password` twice without a salt produced identical hashes, using two different random salts produced different hashes for that same password.

The pepper demonstration stored the salt and hash in a mock record and kept a separate, randomly generated pepper in memory. The correct password and pepper verified successfully, a wrong password or a different pepper failed verification. The pepper is temporary and changes when this demonstration restarts.

A salt makes each user's password hash distinct and prevents reuse of precomputed hashes across different salts. A pepper adds a separate secret to the calculation. This example uses SHA-256 to illustrate the inputs, so it still lacks the per-guess cost of a password-hashing function such as bcrypt, keeping a pepper separate also introduces a secret-management requirement for a real application.

## Section 4 - Time-based one-time passwords

I ran `totp_demo.py`, scanned its QR code using Google Authenticator and entered a code from my phone. The file (evidence/totp.txt) shows `Phone code accepted: True`. Python initially displayed `236402`, and I entered `954495` after the phone code changed. The verifier accepts the current 30-second interval and one interval either side to allow for clock differences.

The phone and Python generate codes from the same shared secret and time interval. Each run creates a fresh secret and QR code. The QR image contains that secret, so it is excluded from the portfolio. This exercise demonstrates the authenticator component; combining it with a password is covered in Section 6.

TOTP avoids relying on SMS delivery, reducing exposure to SIM swapping and interception of text messages. Codes can still be phished, and the shared secret needs protection.


## Section 5 - Dictionary attack challenge

I ran `dictionary_attack.py` against locally generated dummy MD5 and SHA-256 hashes using a list of eight common passwords. The file (evidence/dictionary-attack.txt) shows that `letmein` was recovered after four guesses for both algorithms. The other example was absent from the list and remained unfound after eight guesses.

The successful attempts took 0.007000 ms for MD5 and 0.004600 ms for SHA-256. These short, single-run measurements are affected by overhead and do not establish which algorithm is faster, the attack works by hashing each candidate and comparing the result with the target hash. Failing to find a match only shows that this particular list did not contain the password.

This demonstrates why fast, unsalted hashes are unsuitable for password storage, a unique salt prevents sharing the same precomputed guesses across accounts, while a slow password-hashing function increases the cost of each guess.


## Section 6 - Integrated authentication system

I ran `auth_system.py`, which combines the password checker from Section 1, bcrypt hashing and the TOTP verifier from Section 4. Registration requires at least 12 characters and a score of 5/6, rejects passwords in the common list, and enforces bcrypt's 72-byte input limit. The user dictionary stores a bcrypt hash and a TOTP secret in memory.

The file(evidence/integrated-authentication.txt) shows that weak-password registration was rejected, a valid registration succeeded, and both a wrong password and an invalid five-digit OTP were rejected. I scanned the new QR code in Google Authenticator and successfully logged in using the demo password and a six-digit code from the "NSS Integrated Login" entry.

The system requires both factors for a successful login. It remains a local demonstration: records disappear on exit, and it lacks persistent secret protection, rate limiting, account recovery and tracking to reject reused OTPs within their acceptance window. Its password policy also inherits the simple meter's limitations.

## Reflection

The dictionary attack made the risk of predictable passwords clearer: hashing did not prevent recovery when the password appeared in the guessing list. Bcrypt added a noticeable cost per hash, while the salt demonstration showed why identical passwords should not produce identical stored hashes. Adding a phone code let me test a second factor alongside the password, including failed login attempts. A useful next improvement would be to add attempt limits and reject OTP reuse.
