"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""


def vigenere(text: str, key: str, encrypt: bool) -> str:
    """Perform vigenere cipher encryption/decryption.

    Args:
        text (str): The text to encrypt/decrypt.
        key (str): The key to use for encryption/decryption.
        encrypt (bool): Whether to encrypt (True) or decrypt (False).

    Returns:
        str: The encrypted or decrypted text.
    """
    # Normalise keys for case-insensitivity.
    key = key.upper()
    key_length = len(key)
    key_index = 0
    result = ""

    for char in text:
        if char.isalpha():
            # If the character is a letter, we shift by the corresponding
            # letter in the key based on the current position in the text.
            shift = ord(key[key_index % key_length]) - ord("A")

            if not encrypt:
                shift = -shift

            base = ord("A") if char.isupper() else ord("a")
            new_char = chr((ord(char) - base + shift) % 26 + base)

            result += new_char

            key_index += 1

        else:
            # We ignore non-letter characters, so we can just add them to the
            #  result without transforming them.
            result += char

    return result


def main() -> None:
    """Run the main program."""
    operation, key = input().split()
    lines = []

    while True:
        try:
            line = input() + "\n"

        except EOFError:
            break

        lines.append(line)

    full_input = "".join(lines)
    result = vigenere(full_input, key, encrypt=(operation == "e"))

    print(result, end="")


if __name__ == "__main__":
    main()
