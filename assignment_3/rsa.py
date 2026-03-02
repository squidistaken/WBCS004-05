"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import sys


def rsa(
    p: int, q: int, e: int, numbers: list[int], encrypt: bool
) -> list[int]:
    """Peform RSA encryption/decryption.

    Args:
        p (int): The first prime number.
        q (int): The second prime number.
        e (int): The public exponent.
        numbers (list[int]): The numbers to encrypt/decrypt.
        encrypt (bool): Whether to encrypt or decrypt.

    Returns:
        list[int]: A list of the encrypted/decrypted numbers.
    """
    # Create public key.
    # N = pq as the modulus.
    n = p * q

    # Euler's theorem phi(N); p and q are primes.
    phi = (p - 1) * (q - 1)

    if encrypt:
        exponent = e
    else:
        # Create private key.
        # d as the decryption exponent.
        exponent = pow(e, -1, phi)

    # Encryption: Raise to power e.
    # Decryption: Perform modular exponentiation.
    return [pow(num, exponent, n) for num in numbers]


def main() -> None:
    """Run the main program."""
    raw_data = sys.stdin.read().split()
    operator = raw_data[0]

    if operator == "e":
        encrypt = True

    elif operator == "d":
        encrypt = False

    else:
        encrypt = False

    p = int(raw_data[1])
    q = int(raw_data[2])
    e = int(raw_data[3])
    numbers = [int(x) for x in raw_data[4:]]
    output = rsa(p, q, e, numbers, encrypt=encrypt)

    sys.stdout.write("\n".join(map(str, output)) + "\n")


if __name__ == "__main__":
    main()
