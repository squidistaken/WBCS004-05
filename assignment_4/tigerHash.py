"""
Marcus Persson, S5343798
Kim Wattez, S5499283
"""

import sys
import struct
from constants import SBOX_1, SBOX_2, SBOX_3, SBOX_4
from typing import Tuple, List


class TigerHash:
    def __init__(self) -> None:
        """Initialise the Tiger Hash"""
        # Python limitation where we need to mask 64 bits
        self.mask64 = 0xFFFFFFFFFFFFFFFF
        self.sboxes = [SBOX_1, SBOX_2, SBOX_3, SBOX_4]

        # Initial state variables (h0, h1, h2)
        self.h = [0x0123456789ABCDEF, 0xFEDCBA9876543210, 0xF096A5B4C3B2E187]

    def _pad_message(self, message: bytes) -> bytearray:
        """Pad a message to a multiple of 64 bytes.

        Args:
            message (bytes): The message.

        Returns:
            bytearray: A paddeda message.
        """
        msg = bytearray(message)
        original_len_bits = len(msg) * 8

        msg.append(0x01)

        while len(msg) % 64 != 56:
            msg.append(0x00)

        # Append original length.
        msg += struct.pack("<Q", original_len_bits)
        return msg

    def _round(
        self, a: int, b: int, c: int, x: int, mul: int
    ) -> Tuple[int, int, int]:
        """Perform a single non-linear mixing round.

        Args:
            a (int): The 64-bit state register A.
            b (int): The 64-bit state register B.
            c (int): The 64-bit state register C.
            x (int): The 64-bit message word of the current round.
            mul (int): The multiplier for the pass.

        Returns:
            Tuple[int, int, int]: The updated state registers.
        """
        # XOR word into c.
        c = (c ^ x) & self.mask64

        # Subtract S-box lookup.
        a = (
            a
            - (
                self.sboxes[0][(c >> 0) & 0xFF]
                ^ self.sboxes[1][(c >> 16) & 0xFF]
                ^ self.sboxes[2][(c >> 32) & 0xFF]
                ^ self.sboxes[3][(c >> 48) & 0xFF]
            )
        ) & self.mask64

        # Add S-box lookup.
        b = (
            b
            + (
                self.sboxes[3][(c >> 8) & 0xFF]
                ^ self.sboxes[2][(c >> 24) & 0xFF]
                ^ self.sboxes[1][(c >> 40) & 0xFF]
                ^ self.sboxes[0][(c >> 56) & 0xFF]
            )
        ) & self.mask64

        b = (b * mul) & self.mask64
        return a, b, c

    def _pass_block(
        self, a: int, b: int, c: int, w: List[int], mul: int
    ) -> Tuple[int, int, int]:
        """Execute the 8-round pass.

        Args:
            a (int): The 64-bit state register A.
            b (int): The 64-bit state register B.
            c (int): The 64-bit state register C.
            w (List[int]): The list of 64-bit integers representing the current
                           key schedule block.
            mul (int): The multiplier for the pass.

        Returns:
            Tuple[int, int, int]: A tuple of the updated state registers.
        """
        a, b, c = self._round(a, b, c, w[0], mul)
        b, c, a = self._round(b, c, a, w[1], mul)
        c, a, b = self._round(c, a, b, w[2], mul)
        a, b, c = self._round(a, b, c, w[3], mul)
        b, c, a = self._round(b, c, a, w[4], mul)
        c, a, b = self._round(c, a, b, w[5], mul)
        a, b, c = self._round(a, b, c, w[6], mul)
        b, c, a = self._round(b, c, a, w[7], mul)

        return a, b, c

    def _key_schedule(self, w: List[int]) -> List[int]:
        """Generate the next 8-word key schedule block.

        Args:
            w (List[int]): The 8-word message schedule block.

        Returns:
            List[int]: A new 8-word key schedule block.
        """
        # First half.
        # Constant 1.
        w[0] = (w[0] - (w[7] ^ 0xA5A5A5A5A5A5A5A5)) & self.mask64
        w[1] ^= w[0]
        w[1] &= self.mask64
        w[2] = (w[2] + w[1]) & self.mask64
        w[3] = (
            w[3] - (w[2] ^ ((~w[1] & self.mask64) << 19) & self.mask64)
        ) & self.mask64
        w[4] ^= w[3]
        w[4] &= self.mask64
        w[5] = (w[5] + w[4]) & self.mask64
        w[6] = (
            w[6] - (w[5] ^ ((~w[4] & self.mask64) >> 23) & self.mask64)
        ) & self.mask64
        w[7] ^= w[6]
        w[7] &= self.mask64

        # Second half.
        w[0] = (w[0] + w[7]) & self.mask64
        w[1] = (
            w[1] - (w[0] ^ ((~w[7] & self.mask64) << 19) & self.mask64)
        ) & self.mask64
        w[2] ^= w[1]
        w[2] &= self.mask64
        w[3] = (w[3] + w[2]) & self.mask64
        w[4] = (
            w[4] - (w[3] ^ ((~w[2] & self.mask64) >> 23) & self.mask64)
        ) & self.mask64
        w[5] ^= w[4]
        w[5] &= self.mask64
        w[6] = (w[6] + w[5]) & self.mask64

        # Constant 2.
        w[7] = (w[7] - (w[6] ^ 0x0123456789ABCDEF)) & self.mask64

        return w

    def __call__(self, message: bytes) -> bytes:
        """Compute the Tiger Hash.

        Args:
            message (bytes): The message to hash.

        Returns:
            bytes: A hash of the message.
        """
        padded_msg = self._pad_message(message)

        for i in range(0, len(padded_msg), 64):
            w = list(struct.unpack("<8Q", padded_msg[i : i + 64]))
            a, b, c = self.h
            aa, bb, cc = a, b, c

            # Standard order.
            a, b, c = self._pass_block(a, b, c, w, 5)
            w = self._key_schedule(w)

            # Rotate right.
            c, a, b = self._pass_block(c, a, b, w, 7)
            w = self._key_schedule(w)

            # Rotate right again.
            b, c, a = self._pass_block(b, c, a, w, 9)

            # XOR with the saved a.
            self.h[0] = (aa ^ a) & self.mask64

            # Subtract with the saved b.
            self.h[1] = (b - bb) & self.mask64

            # Added with the saved c.
            self.h[2] = (cc + c) & self.mask64

        return struct.pack("<3Q", *self.h)


def main():
    """Run the main program."""
    message = sys.stdin.buffer.read()
    result = TigerHash()(message)

    sys.stdout.buffer.write(result)

    # For verification.
    # print("\n" + result.hex())


if __name__ == "__main__":
    main()
