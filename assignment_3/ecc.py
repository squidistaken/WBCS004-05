"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

"""
Some links i used:
https://cryptodecoded.net/understanding-ecc-math/
https://fiveable.me/elliptic-curves/unit-1/elliptic-curve-point-doubling/study-guide/wuyyJfJTvdB2O7dO
https://github.com/PAARTHARNAZ/ecc-python/blob/main/ECC.py

I think im almost there, but there is some things in the math that
are not quite right.

If you wonder why im doing the %mod at the end of everything,
The numbers got so bit it wasnt funny, so i figured I havent
used mod too much yet, Ill just do that. problem might be in
that :)


"""

def point_add(key: tuple, point: tuple, a: int, mod: int) -> tuple:
    """
    Performs the point doubling of the multiplication.
    something in the math is not workinggggg
    """
    x1, y1 = key
    x2, y2 = point

    if key == point:
        #point doubling
        lam = ((3 * (x1 ** 2) + a) * pow(2 * y1, -1, mod)) % mod
    else:
        #point adding
        lam = ((y2 - y1) * pow(x2 - x1, -1, mod)) % mod

    #get new points
    new_x = ((lam ** 2) - (2 * x1)) % mod
    new_y = ((lam * (x1 - new_x)) - y1) % mod
    return (new_x, new_y)


def multiplier(key: int, point: tuple, a: int, modulo: int) -> tuple:
    """
    Multiplies the key with the point.
    """
    result = point
    #loop through the key and for every step do the point adding
    for _ in range(key):
        result = point_add(result, point, a, modulo)
        print(result)
    return result


def main():
    #get input
    base_point = eval(input())
    a, b, modulo = map(int, input().split())
    m_private, n_private = map(int, input().split())

    #get a public key
    m_public = multiplier(m_private, base_point, a, modulo)

    #get shared key
    key_shared = multiplier(n_private, m_public, a, modulo)

    print(f"({key_shared[0]}, {key_shared[1]})")


if __name__ == "__main__":
    main()