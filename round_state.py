"""photon generation by random"""

import random
# Import `random`, used to generate Alice's three bits, three bases, and the random readings for measurements in the wrong basis.

class RoundState:
    # The class puts the five sets of records into a single round object
    def __init__(self):
        self.alice_bits = []
        self.alice_bases = []
        self.eve_bits = []
        self.eve_bases = []
        self.bob_bits = []


    def reset(self):

        self.alice_bits = [random.randint(0, 1) for _ in range(3)]
        self.alice_bases = [random.choice(["+", "×"]) for _ in range(3)]
        self.eve_bits.clear()
        self.eve_bases.clear()
        self.bob_bits.clear()
# a list comprehension repeats three times to generate the data

def measure(bit, prepared_basis, detector_basis):
    if prepared_basis == detector_basis:
        return bit
    return random.randint(0, 1)
# measure uses if to compare the preparation basis with the measurement basis


def digits(bits):
    return "".join(str(bit) for bit in bits)
# digits uses a generator expression to convert the bits to strings one by one, then uses join to concatenate them into the key