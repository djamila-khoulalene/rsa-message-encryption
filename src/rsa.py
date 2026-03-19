from utils import gcd, mod_inverse, is_prime


def generate_keys(p, q):
    if not is_prime(p) or not is_prime(q):
        raise ValueError("p et q doivent être premiers.")

    if p == q:
        raise ValueError("p et q doivent être différents.")

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537
    if gcd(e, phi) != 1:
        e = 3
        while e < phi:
            if gcd(e, phi) == 1:
                break
            e += 2

    d = mod_inverse(e, phi)

    public_key = (e, n)
    private_key = (d, n)

    return public_key, private_key


def encrypt(message, public_key):
    e, n = public_key
    encrypted = [pow(ord(char), e, n) for char in message]
    return encrypted


def decrypt(ciphertext, private_key):
    d, n = private_key
    decrypted = ''.join(chr(pow(char, d, n)) for char in ciphertext)
    return decrypted