"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import sys


def rc4(key: bytes, data: bytes) -> bytes:
    """Perform RC4 Stream Cipher.

    Args:Perform
        key (bytes): The key.
        data (bytes): The data.

    Returns:
        bytes: The encrypted/decrypted data.
    """
    # Initialise a lookup table
    s = list(range(256))
    j = 0

    for i in range(256):
        j = (j + s[i] + key[i % len(key)]) % 256
        s[i], s[j] = s[j], s[i]

    i = j = 0

    # Discard initial bytes for attack prevention, as the first 256 bytes are
    # biased and need to be dropped.
    for _ in range(256):
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        # This byte is temporary and will be unused.
        _ = s[(s[i] + s[j]) % 256]

    # Generate keystream bytes.
    stream = bytearray()

    for byte in data:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        t = s[(s[i] + s[j]) % 256]

        stream.append(byte ^ t)

    output = bytes(stream)

    return output


def main() -> None:
    """Run the main program."""
    raw_input = sys.stdin.buffer.read()
    idx = raw_input.index(0xFF)
    key = raw_input[:idx]
    data = raw_input[idx + 1 :]
    output = rc4(key, data)

    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main()
