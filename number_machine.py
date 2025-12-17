class NumberMachine:
    """
    Operates on five-digit integers:
    - reverse_number(n): returns digits reversed
    - sum_digits(n): returns sum of digits
    - increment_digits(n): adds 1 to each digit, rolling over 9->0
    """
    @staticmethod
    def _validate(n: int) -> None:
        if not isinstance(n, int):
            raise ValueError("Input must be an integer")
        if n < 0 or n > 99999:
            raise ValueError("Input must be a non-negative integer up to 5 digits")
        # Allow numbers with fewer than 5 digits (leading zeros conceptually)

    @staticmethod
    def reverse_number(n: int) -> int:
        NumberMachine._validate(n)
        rev = 0
        x = n
        # Build reversed by extracting least-significant digit first
        while True:
            rev = rev * 10 + (x % 10)
            x //= 10
            if x == 0:
                break
        return rev

    @staticmethod
    def sum_digits(n: int) -> int:
        NumberMachine._validate(n)
        s = 0
        x = n
        while x > 0:
            s += x % 10
            x //= 10
        return s

    @staticmethod
    def increment_digits(n: int) -> int:
        """
        Add 1 to each digit, rolling over by mod 10.
        Example: 12391 -> 23402
        """
        NumberMachine._validate(n)
        x = n
        out = 0
        place = 1
        if x == 0:
            # 0 -> 1
            return 1
        while x > 0:
            d = x % 10
            nd = (d + 1) % 10
            out += nd * place
            place *= 10
            x //= 10
        return out


if __name__ == "__main__":
    nm = NumberMachine()
    print(nm.reverse_number(12345))     # 54321
    print(nm.sum_digits(12345))         # 15
    print(nm.increment_digits(12391))   # 23402
    print(nm.increment_digits(99999))   # 00000 -> 0
