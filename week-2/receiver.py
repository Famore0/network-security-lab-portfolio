"""Receive one trusted local worksheet payload and decrypt it.

pickle.loads can execute code: never expose this teaching receiver to a network
or connect an untrusted client. AES-CFB does not authenticate the message.
"""

import pickle
import socket
from pathlib import Path

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.decrepit.ciphers.modes import CFB

HERE = Path(__file__).resolve().parent


def main():
    private_key = serialization.load_pem_private_key(
        (HERE / "private_key.pem").read_bytes(), password=None,
    )
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("127.0.0.1", 65432))
        s.listen(1)
        s.settimeout(60)
        print("Waiting for connection on 127.0.0.1:65432...", flush=True)
        conn, addr = s.accept()
        with conn:
            conn.settimeout(10)
            print(f"Connected by {addr}", flush=True)
            data = bytearray()
            while True:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                data.extend(chunk)
                if len(data) > 65536:
                    raise ValueError("Payload exceeds the 64 KiB teaching-demo limit")

    # Worksheet format: only accept a payload from our trusted local sender.
    encrypted_key, iv, encrypted_message = pickle.loads(data)
    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
    )
    decryptor = Cipher(algorithms.AES(aes_key), CFB(iv)).decryptor()
    message = decryptor.update(encrypted_message) + decryptor.finalize()
    print("Decrypted message:", message.decode("utf-8"))


if __name__ == "__main__":
    main()
