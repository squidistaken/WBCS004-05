"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import sys


def feistel(key: bytes, data: bytes, encrypt: bool) -> bytes:
    """Perform Feistel Cipher.

    Args:
        key (bytes): The key.
        data (bytes): The data.
        encrypt (bool): Whether to encrypt (True) or decrypt (False).

    Returns:
        bytes: The encrypted/decrypted data.
    """
    # As the key size is a multiple of 4, each 4-byte chunk is one key.
    keys = [key[i : i + 4] for i in range(0, len(key), 4)]

    if not encrypt:
        # If we are decrypting, we reverse the keys.
        # Thankfully, the cipher is symmetric, so the logic below handles
        # itself.
        keys[::-1]

    result = bytearray()

    for i in range(0, len(data), 8):
        block = data[i : i + 8]
        lh = block[:4]
        rh = block[4:]

        for k in keys:
            # RH becomes the LH.
            new_lh = rh

            # LH XOR f(key) becomes the RH.
            new_rh = bytes(left ^ k for left, k in zip(lh, k))
            lh, rh = new_lh, new_rh

        result.extend(lh + rh)

    output = bytes(result)

    return output


def main() -> None:
    """Run the main program."""
    raw_input = sys.stdin.buffer.read()
    idx_1 = raw_input.index(0xFF)
    idx_2 = raw_input.index(0xFF, idx_1 + 1)
    operation = raw_input[:idx_1]
    key = raw_input[idx_1 + 1 : idx_2]
    data = raw_input[idx_2 + 1 :]

    if operation == b"\x65":
        encrypt = True

    elif operation == b"\x64":
        encrypt = False

    else:
        encrypt = False

    output = feistel(key, data, encrypt=encrypt)

    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main()
