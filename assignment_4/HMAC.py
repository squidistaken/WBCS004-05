"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import sys
from tigerHash import TigerHash

# Constant as the key is should be a constant 64 bytes.
BYTE_SIZE = 64


def hmac(key: bytes, message: bytes) -> bytes:
    """Compute the HMAC algorithm using the Tiger Hash.

    Args:
        key (bytes): The key.
        message (bytes): The message.

    Returns:
        bytes: A hash of the message.
    """
    if len(key) < BYTE_SIZE:
        # If the key is less than 64 bytes, we need to pad the key to match it.
        key_padded = key + b"\x00" * (BYTE_SIZE - len(key))
    else:
        key_padded = key

    # Create the inner/outer (padded) keys by XORing with ipad and opad.
    key_ipad = bytes(x ^ 0x36 for x in key_padded)
    key_opad = bytes(x ^ 0x5C for x in key_padded)

    # Compute inner and outer hashes.
    inner_hash = TigerHash()(key_ipad + message)
    outer_hash = TigerHash()(key_opad + inner_hash)

    return outer_hash


def main():
    """Run the main program."""
    input_data = sys.stdin.buffer.read()
    parts = input_data.split(b"\xff", 1)
    key = parts[0]
    message = parts[1]

    result = hmac(key, message)

    sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main()
