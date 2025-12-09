import hashlib
from cryptography.fernet import Fernet


def hash_message(message: str) -> str:
    """
    Return the SHA-256 hash (hex string) of the input message.
    """
    return hashlib.sha256(message.encode("utf-8")).hexdigest()


def main():
    print("=== Simple Cryptography Demo (SHA-256 + Symmetric Encryption) ===")

    # 1. Accept user input
    plaintext = input("Enter a message to hash and encrypt: ")

    if not plaintext:
        print("You must enter a non-empty message.")
        return

    # 2. Hash the input using SHA-256
    original_hash = hash_message(plaintext)
    print(f"\n[1] Original message: {plaintext}")
    print(f"[2] SHA-256 hash of original message:\n    {original_hash}")

    # 3. Generate a symmetric key and encrypt the message (AES via Fernet)
    # Fernet uses a randomly generated key under the hood (high entropy).
    key = Fernet.generate_key()
    cipher = Fernet(key)

    print(f"\n[3] Generated symmetric key (base64-encoded):\n    {key.decode('utf-8')}")

    ciphertext = cipher.encrypt(plaintext.encode("utf-8"))
    print(f"\n[4] Encrypted ciphertext (token):\n    {ciphertext.decode('utf-8')}")

    # 4. Decrypt the content
    decrypted_bytes = cipher.decrypt(ciphertext)
    decrypted_text = decrypted_bytes.decode("utf-8")
    print(f"\n[5] Decrypted plaintext:\n    {decrypted_text}")

    # 5. Verify integrity via hash comparison
    decrypted_hash = hash_message(decrypted_text)
    print(f"\n[6] SHA-256 hash of decrypted message:\n    {decrypted_hash}")

    if decrypted_hash == original_hash:
        print("\n[7] Integrity check: SUCCESS — hashes match. Data not altered.")
    else:
        print("\n[7] Integrity check: FAILURE — hashes do NOT match!")


if __name__ == "__main__":
    main()
