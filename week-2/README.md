# Week 2 - RSA and AES Encryption over Python Sockets

## Aim

Reproduce the hybrid encryption example in "NSSec_W02_Sem.pdf", pages 3-5: generate an RSA key pair, encrypt a message using AES, send the encrypted data through a local TCP socket, and recover the original message at the receiver.

## Method

1. `generate_keys.py` creates a 2048-bit RSA key pair with public exponent 65537. The private key uses PEM/PKCS8 and the public key uses PEM/SubjectPublicKeyInfo.
2. `sender.py` creates a random 32-byte AES key and 16-byte IV, then encrypts the message using AES-256 in CFB mode.
3. The sender encrypts the AES key with the recipient's RSA public key using OAEP with SHA-256 for both the hash and MGF1.
4. The RSA-encrypted AES key, IV and encrypted message are serialised together using the worksheet's `pickle` format and sent to `127.0.0.1:65432`.
5. `receiver.py` collects the TCP stream until the sender closes the connection. It uses the RSA private key to recover the AES key, then uses that key and the IV to decrypt the message.

RSA protects the short AES key; AES encrypts the message. The AES key is not transmitted in plaintext. The IV does not need to be secret, but a fresh random IV is generated for each message. Both programs share the same local folder to simulate public-key distribution; this is not an authenticated network key exchange.

## Running the exercise

Requires Python 3.11 or newer. The recorded run used Python 3.12.14 and cryptography 50.0.2.

From the repository root, create an environment on a fresh machine:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r week-02/requirements.txt
.venv/bin/python week-02/generate_keys.py
```

After creating the environment and generating the keys, start the receiver. In terminal 1, from the repository root:

```sh
.venv/bin/python week-02/receiver.py
```

In terminal 2, also from the repository root:

```sh
.venv/bin/python week-02/sender.py
```

The receiver handles one connection and exits, restart it before each subsequent send. The key generator refuses to replace existing keys, the keys are stored beside the scripts and excluded from Git.

## Results and evidence

The [execution log](evidence/run.txt) contains the receiver and sender output captured during a local run in two Terminal windows.

The receiver printed:

```text
Decrypted message: Hello from the secure sender! This is confidential.
```

| Check | Observed result |
| Local sender and receiver | The sender reported successful transmission and the receiver recovered the exact original message. |
| Message sizes | 51-byte plaintext and 51-byte ciphertext; CFB does not add padding. |
| AES material | 32-byte key and 16-byte IV. |
| RSA-encrypted AES key | 256 bytes, corresponding to the 2048-bit RSA modulus. |

A successful local round trip demonstrates functionality, rather than proving the protocol secure against an attacker, this run did not test tampering, incorrect keys or other adversarial inputs.


## Security analysis

The exercise demonstrates confidentiality through hybrid encryption. RSA-OAEP allows the sender to protect an AES key using the recipient's public key, while AES handles the message. Keeping the private key secret is essential.

The example has several limitations:

- **Integrity:** AES-CFB does not authenticate ciphertext, so this design has no built-in check for message tampering. An authenticated mode such as AES-GCM would address this part of the design.
- **Identity:** Encrypting to a public key does not prove who sent the message. The public key must also be distributed authentically to avoid substitution.
- **Serialisation:** Python warns that unpickling malicious data can execute arbitrary code. The worksheet format is retained only for a trusted local demonstration. A redesigned receiver should use a constrained format such as JSON with Base64 fields, validate lengths and types, and authenticate the message.
- **Key storage:** The private key is unencrypted on disk, following the worksheet. Owner-only permissions and Git exclusions help, but do not provide encrypted storage.
- **Availability:** Timeouts and a size limit bound some resource use, but this single-connection server does not provide resilience against denial of service. Loopback binding restricts access to the local machine; it does not authenticate local clients.

For a deployed service, an established protocol such as TLS would be preferable to extending this teaching protocol. The demo does not implement sender authentication, replay protection or forward secrecy.

## Technical reflection

The practical shows how asymmetric and symmetric encryption can work together: RSA protects a small session key and AES protects the message. Correctly recovering the text verifies that the sender and receiver agree on the keys, mode, IV and OAEP parameters.

The limitations of CFB illustrate the distinction between confidentiality and integrity, an encrypted message can still be modified, so successful decryption alone is not evidence of authenticity. The example also connects networking to cryptography: TCP carries a stream of bytes, so the receiver must collect the whole payload rather than assume one `recv()` call contains the complete message.

This provides practical evidence for the Python, networking and GitHub development goals recorded in Week 1. It does not demonstrate security-monitoring or incident-response experience.





