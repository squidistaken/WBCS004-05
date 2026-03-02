import sys

"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""


def encrypt(plaintext: bytes, key: bytes) -> bytes:
    """
    Encrypts the messages using the key from plain text
    to binary.

    Args:
        key (bytes): The key to use when encrypting the message.
        plaintext (bytes): The text message.

    Return:
        ciphertext (bytes): The encrypted message in binary.
    """
    ciphertext = bytes([p ^ k for p, k in zip(plaintext, key)])
    return ciphertext


def main():
    """Run the main program."""
    # Read input
    string = sys.stdin.buffer.read()

    # Split key and text
    split_idx = string.index(0xFF)
    key = string[:split_idx]
    text = string[split_idx + 1 :]

    # Encrypt message to binary
    binary = encrypt(text, key)

    # Output message
    sys.stdout.buffer.write(binary)


if __name__ == "__main__":
    main()
