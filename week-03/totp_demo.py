"""Week 3, Section 4: compare TOTP codes with a phone authenticator."""

from pathlib import Path
import time

import pyotp
import qrcode


class TOTPAuthenticator:
    def __init__(self, secret=None):
        self.secret = secret or pyotp.random_base32()
        self.totp = pyotp.TOTP(self.secret, digits=6, interval=30)

    def save_qr(self, path):
        uri = self.totp.provisioning_uri(
            name="student@nss-lab.test",
            issuer_name="NSS Week 3 Lab",
        )
        qrcode.make(uri).save(str(path))

    def current_code(self):
        return self.totp.now()

    def verify(self, code):
        # Accept the current interval and one interval either side for clock drift.
        return self.totp.verify(code.strip(), valid_window=1)


def main():
    authenticator = TOTPAuthenticator()
    qr_path = Path(__file__).resolve().with_name("totp_qr.png")
    authenticator.save_qr(qr_path)

    print("Section 4 - TOTP authenticator demo")
    print("QR code saved to:", qr_path)
    print("Open that image and scan it using your phone's authenticator app.")
    print("The new entry will be called NSS Week 3 Lab.")
    print("Each run creates a new demo secret, so scan the newly generated QR code.")
    input("Press Enter after adding the account on your phone: ")

    while True:
        print("Current Python code:", authenticator.current_code())
        print("Seconds until the next code:", 30 - int(time.time()) % 30)
        code = input("Enter the six-digit code from your phone: ")
        accepted = authenticator.verify(code)
        print("Phone code accepted:", accepted)
        if accepted:
            break
        print("Try the current phone code again. Both devices need the correct time.")

    print("Python and the phone use the same shared secret and time-based algorithm.")


if __name__ == "__main__":
    main()
