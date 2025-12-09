This project is a simple cryptography demo that takes a message from the user, creates a SHA-256 hash of it, encrypts it using AES (through Python’s cryptography library), and then decrypts it back to its original form. After decryption, the program hashes the message again and compares the two hashes to confirm that nothing was altered along the way. This gives a clear example of how hashing, encryption, and integrity checks work together in a real system.

How This Demonstrates the CIA Triad

Confidentiality:
The message is protected using symmetric encryption. A random AES key is generated each time the program runs, ensuring that only someone with that key can decrypt and read the message. This keeps the data private.

Integrity:
The program uses SHA-256 to create a unique hash of the message before and after encryption/decryption. If the hashes match, it proves the message stayed exactly the same. This shows how hashing is used to verify that data has not been changed or tampered with.

Availability:
The script is straightforward and requires only Python and one package. Because it runs locally and doesn’t require a server or external service, a user can always encrypt, decrypt, and verify messages whenever they need to. This supports availability for authorized users.

Entropy and Key Generation

The encryption key is generated using a secure random number generator, which provides high entropy—meaning strong unpredictability. Good entropy is essential because predictable or low-quality keys are easy for attackers to crack. By using a securely generated key, the program ensures that the encryption remains strong and resistant to brute-force attacks.