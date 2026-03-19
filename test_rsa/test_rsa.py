import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from rsa import generate_keys, encrypt, decrypt


def test_rsa_encryption_decryption():
    public_key, private_key = generate_keys(61, 53)
    message = "Bonjour"
    encrypted = encrypt(message, public_key)
    decrypted = decrypt(encrypted, private_key)

    assert decrypted == message