"""Generate the worksheet's RSA key pair for this local teaching demo."""

import os
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

HERE = Path(__file__).resolve().parent


def main():
    private_path = HERE / "private_key.pem"
    public_path = HERE / "public_key.pem"
    if private_path.exists() or public_path.exists():
        raise SystemExit("Keys already exist. Reuse them, or remove both to regenerate.")

    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    # NoEncryption matches the worksheet; restrict the private file to this user.
    with os.fdopen(os.open(private_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        ))
    with public_path.open("xb") as f:
        f.write(private_key.public_key().public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ))
    print("Keys saved: private_key.pem, public_key.pem")
    print("RSA: 2048 bits; public exponent: 65537")


if __name__ == "__main__":
    main()
