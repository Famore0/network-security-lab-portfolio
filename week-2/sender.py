"""Encrypt and send the worksheet message to the local receiver."""

import os
import pickle
import socket
from pathlib import Path

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.decrepit.ciphers.modes import CFB

HERE = Path(__file__).resolve().parent
MESSAGE = b"Hello from the secure sender! This is confidential."


def main():
    public_key = serialization.load_pem_public_key((HERE / "public_key.pem").read_bytes())
    aes_key = os.urandom(32)
    iv = os.urandom(16)

    encryptor = Cipher(algorithms.AES(aes_key), CFB(iv)).encryptor()
    encrypted_message = encryptor.update(MESSAGE) + encryptor.finalize()
    encrypted_key = public_key.encrypt(
        aes_key,
        padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
    )
    # Retained to reproduce the worksheet; the receiver must trust the sender.
    payload = pickle.dumps((encrypted_key, iv, encrypted_message))
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(10)
        s.connect(("127.0.0.1", 65432))
        s.sendall(payload)
    print(f"AES key: {len(aes_key)} bytes; IV: {len(iv)} bytes")
    print(f"RSA-encrypted AES key: {len(encrypted_key)} bytes")
    print(f"Plaintext: {len(MESSAGE)} bytes; ciphertext: {len(encrypted_message)} bytes")
    print("Encrypted message sent!")


if __name__ == "__main__":
    main()
