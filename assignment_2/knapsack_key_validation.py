"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import math
import sys


def validate_knapsack(
    m: int, n: int, private_key: list[int], public_key: list[int]
) -> int:
    """Validate a superincreasing knapsack.

    Args:
        m (int): The multiplier.
        n (int): The modulus.
        private_key (list[int]): The private key.
        public_key (list[int]): The public key.

    Returns:
        int: -1 if the private key is invalid, 0 if the public key is invalid,
             or 1 if both the public and private key are valid.
    """
    # Validate private key.
    running_sum = 0

    for val in private_key:
        if val <= running_sum:
            return -1

        running_sum += val

    # The multiplier must be greater than the sum of all elements.
    if n <= running_sum:
        return -1

    # m, n must be coprime.
    if math.gcd(m, n) != 1:
        return -1

    # Validate public key.
    for i in range(len(private_key)):
        expected = (private_key[i] * m) % n

        if expected != public_key[i]:
            return 0

    return 1


def main() -> None:
    """Run the main program."""
    raw_data = sys.stdin.read().split()
    m = int(raw_data[0])
    n = int(raw_data[1])
    remaining_data = raw_data[2:]
    idx = len(remaining_data) // 2
    private_key = [int(x) for x in remaining_data[:idx]]
    public_key = [int(x) for x in remaining_data[idx:]]
    output = validate_knapsack(m, n, private_key, public_key)

    print(output)


if __name__ == "__main__":
    main()
