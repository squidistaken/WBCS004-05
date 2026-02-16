"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import string

def shift(status, line, shift):
    if (shift % 26 == 0):
        return line
    
    cipher = []
    for char in line:
        if char.islower():
            base = ord('a')
            if status == "encrypt": 
                new_char = chr((ord(char) - base + shift) % 26 + base)
            else:
                new_char = chr((ord(char) - base - shift) % 26 + base)
            cipher.append(new_char)

        elif char.isupper():
            base = ord('A')
            if status == "encrypt":
                new_char = chr((ord(char) - base + shift) % 26 + base)
            else:
                new_char = chr((ord(char) - base - shift) % 26 + base)
            cipher.append(new_char)

        else:
            cipher.append(char)
    return cipher

def mapping(status, line, map):
    alphabet = string.ascii_lowercase
    cipher = []
    dict1 = {}

    if status == "encrypt":
        for idx in range(26):
            dict1[alphabet[idx]] = map[idx]
            dict1[alphabet[idx].upper()] = map[idx].upper()
    else:
        for idx in range(26):
            dict1[map[idx]] = map[alphabet[idx]]
            dict1[map[idx].upper()] = alphabet[idx].upper()

    for char in line:
        if char in dict1:
            cipher.append(dict1[char])
        else:
            cipher.append(char)
    return cipher

def encrypt(line, action):
    if len(action) == 26:
        cipher = mapping("encrypt", line, action)
    else:
        cipher = shift("encrypt", line, int(action))
    return "".join(cipher)

def decrypt(line, action):
    if len(action) == 26:
        plain = mapping("decrypt", line, action)
    else:
        plain = shift("decrypt", line, int(action))
    return "".join(plain)

def main():
    requests = input().split(" ")
    lines = []

    while True:
        try:
            line = input()
        except EOFError:
            break
        lines.append(line)

    for idx in range(0, len(requests), 2):
        if requests[idx] == "d":
            lines = [decrypt(line, requests[idx + 1]) for line in lines]
        elif requests[idx] == "e":
            lines = [encrypt(line, requests[idx + 1]) for line in lines]
    
    for line in lines:
        print("".join(line))
    
main()
