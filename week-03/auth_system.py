"""Week 3, Section 6: a local password and TOTP authentication demo.

Records live in memory and disappear when the program exits. This lab does
not implement rate limiting, recovery, persistent storage or OTP replay tracking.
"""

from pathlib import Path

import bcrypt
import pyotp
import qrcode

from password_strength import analyse_password
from totp_demo import TOTPAuthenticator


class AuthenticationSystem:
    def __init__(self):
        self.users = {}

    def register(self, username, password):
        strength = analyse_password(password)
        password_bytes = password.encode("utf-8")
        if (not username or username in self.users or strength["common"]
                or strength["score"] < 5 or len(password) < 12
                or len(password_bytes) > 72):
            return False

        self.users[username] = {
            "password_hash": bcrypt.hashpw(password_bytes, bcrypt.gensalt(rounds=12)),
            "totp_secret": pyotp.random_base32(),
        }
        return True

    def save_enrolment_qr(self, username, path):
        totp = pyotp.TOTP(self.users[username]["totp_secret"])
        uri = totp.provisioning_uri(name=username, issuer_name="NSS Integrated Login")
        qrcode.make(uri).save(str(path))

    def authenticate(self, username, password, code):
        user = self.users.get(username)
        if user is None:
            return False
        password_bytes = password.encode("utf-8")
        if len(password_bytes) > 72:
            return False
        if not bcrypt.checkpw(password_bytes, user["password_hash"]):
            return False
        return TOTPAuthenticator(user["totp_secret"]).verify(code)


def main():
    system = AuthenticationSystem()
    username = "student@nss-lab.test"
    password = "LabDemo!2026"

    print("Section 6 - Integrated authentication system")
    print("Dummy account only. All records disappear when this program exits.")
    print("Weak password registration rejected:", not system.register("weak-user", "password"))
    print("Registration successful:", system.register(username, password))
    print("Stored fields:", ", ".join(system.users[username]))

    # Use a valid TOTP to isolate the wrong-password check.
    current_code = pyotp.TOTP(system.users[username]["totp_secret"]).now()
    print("Wrong password accepted:", system.authenticate(username, "wrong-password", current_code))
    print("Invalid five-digit OTP accepted:", system.authenticate(username, password, "12345"))

    qr_path = Path(__file__).resolve().with_name("auth_qr.png")
    system.save_enrolment_qr(username, qr_path)
    print("QR code saved to:", qr_path)
    print("Scan this NEW image in Google Authenticator.")
    print("Use the entry called NSS Integrated Login.")
    print("Demo username:", username)
    print("Demo password:", password)

    while True:
        entered_password = input("Enter the demo password: ")
        code = input("Enter the six-digit code from NSS Integrated Login: ")
        accepted = system.authenticate(username, entered_password, code)
        print("Password and phone code accepted:", accepted)
        if accepted:
            break
        print("Try again with the demo password and the current code from the new entry.")

    print("Login required both the correct password and a valid phone code.")


if __name__ == "__main__":
    main()
