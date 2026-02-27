"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""


def encrypt(key: list, values: list) -> list:
    """
    Encrypts the messages to ciphertext by using a key.

    Args:
        key (list): The key used in the convertion.
        values (list): The values to convert.
    
    Returns:
        results(list): The encrypted messages, ciphertext.
    """
    results = []
    values = values
    for value in values:
        total = 0
        #Make binary number of the value and reverse it.
        binary = bin(int(value))[2:].zfill(len(key))[::-1]
        for bit, weight in zip(binary, key):
            if bit == '1':
                total += weight
        results.append(total)
    return results


def decrypt(m: int, n: int, key: list, values: list) -> list:
    """
    Decrypts the messages by using the Modular Inverse and
    the superincreasing Knapsack Problem.

    Args:
        m (int): the m value used by the Modular Inverse
        n (int): the n value by the Modular Inverse
        key (list): The key used in the convertion.
        values (list): The values to convert.
    
    Returns:
        results(list): The decrypted messages
    """
    #Get the Modular Inverse of m
    inverse = pow(m, -1, n)
    results = []
    for value in values:
        binary_number = []
        #Get the S, the added value of the number we need
        #from the key
        addition = (value * inverse) % n
        for weight in reversed(key):
            if weight <= addition:
                binary_number.append("1")
                addition -= weight
            else:
                binary_number.append("0")
        #Turn binary number into a integer and add to the
        #results list
        results.append(int("".join(map(str, binary_number)), 2))
    return results


def main():
    """Run the main program."""
    #Take input
    encryption = True if input() == "e" else False

    #Get m and n if we are performing a decryption task
    if not encryption:
        m, n = map(int, input().split())
    
    key = list(map(int, input().split()))

    #Take values
    values = []

    while True:
        try:
            value = input() + "\n"

        except EOFError:
            break

        values.append(int(value))

    #Perform encryption and decryption
    if encryption:
        result = encrypt(key, values)
    
    else:
        result = decrypt(m, n, key, values)

    #Print results
    for value in result:
        print(value)


if __name__ == "__main__":
    main()