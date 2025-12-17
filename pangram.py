import string

def ispangram(str1: str, alphabet: str = string.ascii_lowercase) -> bool:
    """
    Return True if str1 contains every letter in alphabet at least once.
    Assumes no punctuation. Case-insensitive, ignores spaces.
    """
    if not isinstance(str1, str):
        return False
    s = str1.replace(" ", "").lower()
    return set(alphabet).issubset(set(s))


if __name__ == "__main__":
    print(ispangram("The quick brown fox jumps over the lazy dog"))  # True
    print(ispangram("MeerKAT telescope software"))  # Likely False
