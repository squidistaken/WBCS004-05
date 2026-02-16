"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import string


def shift(shift: int, encrypt: bool) -> dict[int, int] | None:
    """Shift the alphabet by a given amount and return a translation table.

    Args:
        shift (int): The amount to shift the alphabet by.
        encrypt (bool): Whether to encrypt (True) or decrypt (False).

    Returns:
        dict[int, int] | None: The translation table or None if no shift is
                               needed.
    """
    s = shift % 26

    if s == 0:
        # If the shift is a multiple of 26, there is no "shift."
        return None

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase

    if encrypt:
        # If encrypting, we shift the alphabet to the left by s positions.
        to_lower = lower[s:] + lower[:s]
        to_upper = upper[s:] + upper[:s]

    else:
        # If decrypting, we shift the alphabet to the right by s positions.
        to_lower = lower[-s:] + lower[:-s]
        to_upper = upper[-s:] + upper[:-s]

    return str.maketrans(lower + upper, to_lower + to_upper)


def mapping(map_str: str, encrypt: bool) -> dict[int, int]:
    """Map the alphabet to the given string and return a translation table.

    Args:
        map_str (str): The string to map the alphabet to.
        encrypt (bool): Whether to encrypt (True) or decrypt (False).

    Returns:
        dict[int, int]: The translation table.
    """
    alphabet = string.ascii_lowercase
    lower_map = map_str
    upper_map = map_str.upper()

    if encrypt:
        # If encrypting, the alphabet is mapped to the string.
        from_chars = alphabet + alphabet.upper()
        to_chars = lower_map + upper_map
    else:
        # If decrypting, the string is mapped to the alphabet.
        from_chars = lower_map + upper_map
        to_chars = alphabet + alphabet.upper()

    return str.maketrans(from_chars, to_chars)


def main() -> None:
    """Run the main program."""
    requests = input().split()
    lines = []

    while True:
        try:
            line = input()

        except EOFError:
            break

        lines.append(line)

    base_alphabet = string.ascii_lowercase + string.ascii_uppercase
    new_alphabet = base_alphabet

    for idx in range(0, len(requests), 2):
        # Encryption ("e"), Decryption ("d").
        operation = requests[idx]

        # Mapping, shift.
        action = requests[idx + 1]

        if len(action) == 26:
            # If the action is a 26 character string, it is a mapping request.
            trans = mapping(action, encrypt=(operation == "e"))

        else:
            # Else, it is a shift request.
            trans = shift(int(action), encrypt=(operation == "e"))

        if trans:
            # Apply translation to alphabet to set up master translation table.
            new_alphabet = new_alphabet.translate(trans)

    # Create master translation table for immediate translation of input lines.
    master_table = str.maketrans(base_alphabet, new_alphabet)

    for line in lines:
        print(line.translate(master_table))


if __name__ == "__main__":
    main()
