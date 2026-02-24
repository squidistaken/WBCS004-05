"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import math


def calculate_std(letter_freq: list) -> float:
    """
    Calculates the standard deviation of a vector of frequencies.

    Args:
        letter_freq (int): the letter frequency

    Returns:
        float: The standard deviation of a vector of frequencies
    """
    mean = sum(letter_freq) / 26
    mean_sqr = sum(x * x for x in letter_freq) / 26
    sqr = mean * mean
    return math.sqrt(mean_sqr - sqr)


def get_keylength(letters: list, lower_bound: int, upper_bound: int) -> int:
    """
    Computes the most likely key size by computing vectors and calculating
    the standard deviations of the frequencies found in each of vectors.

    Args:
        letters (list): The input text
        lower_bound (int): The lower bound of the key length search space
        upper_bound (int): The upper bound of the key length search space

    Returns:
        best_k (int): The most likely key size
    """
    best_k = lower_bound
    highest_std = 0

    results = []

    for k_length in range(lower_bound, upper_bound + 1):
        std = 0
        for i in range(k_length):
            # Compute the k amount of vectors and calculate the std with them.
            vector = [0] * 26
            for freq in range(i, len(letters), k_length):
                # Build the vectors using the letters in the text
                vector[ord(letters[freq]) - ord("a")] += 1
            std += calculate_std(vector)

        results.append((k_length, std))

        if std > highest_std:
            # check if new std is higher than the existing highest std and
            # replace if that is the case.
            best_k = k_length
            highest_std = std

    for k, value in results:
        # Print potential key sizes and their std.
        print(f"The sum of {k} std. devs: {value:.2f}")

    return best_k


def break_vigenere(letters: list, lower_bound: int, upper_bound: int) -> str:
    """
    Computes the most likely key size by computing vectors and calculating
    the standard deviations of the frequencies found in each of vectors.

    Args:
        letters (list): The input text
        lower_bound (int): The lower bound of the key length search space
        upper_bound (int): The upper bound of the key length search space

    Returns:
        key_guess (str): The guess of a potential key
    """
    len_key = get_keylength(letters, lower_bound, upper_bound)

    key_guess = ""

    for idx in range(len_key):
        # compute the freq vector for each idx
        freq = [0] * 26
        for j in range(idx, len(letters), len_key):
            # Go throught the code like C1,C1+k,C1+2k
            freq[ord(letters[j]) - ord("a")] += 1

        # find letter with highest freq, in our case 'e'
        max_freq = freq.index(max(freq))

        # shift character
        shift = (max_freq - (ord("e") - ord("a"))) % 26
        char = chr(ord("a") + shift)

        key_guess += char
    return key_guess


def main() -> None:
    """Run the main program."""
    lower_bound = int(input())
    upper_bound = int(input())

    lines = []

    while True:
        try:
            line = input() + "\n"

        except EOFError:
            break

        lines.append(line)

    full_input = "".join(lines)

    letters = [char.lower() for char in full_input if char.isalpha()]
    key = break_vigenere(letters, lower_bound, upper_bound)

    print("\nKey guess:")
    print(key, end="\n")


if __name__ == "__main__":
    main()
