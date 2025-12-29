import time

class LCG:
    """
    Linear Congruential Generator (LCG)
    Formula: X_{n+1} = (a * X_n + c) % m
    """
    def __init__(self, seed=None, m=2**31, a=1103515245, c=12345):
        # Default values are similar to glibc
        self.m = m
        self.a = a
        self.c = c
        self.state = seed if seed is not None else int(time.time())

    def next(self):
        """Generates the next random number in the sequence."""
        self.state = (self.a * self.state + self.c) % self.m
        return self.state

    def next_float(self):
        """Generates a random float between 0 and 1."""
        return self.next() / self.m

    def generate_sequence(self, count):
        """Generates a sequence of n random numbers."""
        return [self.next() for _ in range(count)]

if __name__ == "__main__":
    # Example usage
    rng = LCG(seed=42)
    print("--- LCG Random Number Generator ---")
    print(f"Parameters: m={rng.m}, a={rng.a}, c={rng.c}")
    print("\nFirst 10 generated numbers:")
    sequence = rng.generate_sequence(10)
    for i, num in enumerate(sequence):
        print(f"{i+1}: {num}")
    
    print("\nFirst 5 generated floats (0.0 - 1.0):")
    for i in range(5):
        print(f"{i+1}: {rng.next_float():.6f}")
