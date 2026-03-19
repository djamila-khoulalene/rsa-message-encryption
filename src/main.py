from rsa import generate_keys, encrypt, decrypt


def main():
    print("=== Mini projet RSA ===")

    p = 61
    q = 53

    public_key, private_key = generate_keys(p, q)

    print(f"Clé publique : {public_key}")
    print(f"Clé privée : {private_key}")

    message = input("Entrez un message à chiffrer : ")

    encrypted_message = encrypt(message, public_key)
    print(f"Message chiffré : {encrypted_message}")

    decrypted_message = decrypt(encrypted_message, private_key)
    print(f"Message déchiffré : {decrypted_message}")


if __name__ == "__main__":
    main()