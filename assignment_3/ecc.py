"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""


def add_point(
    p_1: tuple[int, int], p_2: tuple[int, int], a: int, p: int
) -> tuple[int, int]:
    """Perform point addition or point doubling on an elliptic curve.

    Args:
        p_1 (tuple[int, int]): The first point x1, y1.
        p_2 (tuple[int, int]): The second point x2, y2.
        a (int): The coefficient from the curve equation y^2 = x^3 + ax + b.
        p (int): The prime modulus.

    Returns:
        tuple[int, int]: A point on the curve.
    """
    # Case: Adding the point at infinity.
    if p_1 is None:
        return p_2
    if p_2 is None:
        return p_1

    if p_1 == p_2:
        # Case: Vertical tangent y = 0.
        num = 3 * p_1[0] ** 2 + a
        den = 2 * p_1[1]
    else:
        # Case: Vertical line x1 == x2 and y1 != y2
        num = p_2[1] - p_1[1]
        den = p_2[0] - p_1[0]

    # Modular inverse.
    inv = pow(den, -1, p)
    lam = (num * inv) % p
    res_x = (lam**2 - p_1[0] - p_2[0]) % p
    res_y = (lam * (p_1[0] - res_x) - p_1[1]) % p

    return (res_x, res_y)


def ecc(key: int, point: tuple, a: int, p: int) -> tuple[int, int]:
    """Perform Diffie-Hellman key exchange algorithm featuring Elliptical Curve
    Cryptography.

    Args:
        key (int): The private key.
        point (tuple): The base point.
        a (int): The elliptic curve parameter.
        p (int): The prime modulus.

    Returns:
        tuple[int, int]: A point on the curve.
    """
    result = None
    addend = point

    while key > 0:
        if key % 2 == 1:
            if result is None:
                result = addend

            else:
                result = add_point(result, addend, a, p)

        addend = add_point(addend, addend, a, p)
        key //= 2

    return result


def main():
    base_point = eval(input())
    a, b, modulo = map(int, input().split())
    m_private, n_private = map(int, input().split())
    m_public = ecc(m_private, base_point, a, modulo)
    key_shared = ecc(n_private, m_public, a, modulo)

    print(f"({key_shared[0]}, {key_shared[1]})")


if __name__ == "__main__":
    main()
