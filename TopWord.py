from collections import Counter
from typing import List, Tuple

class TopWords:
    """
    Maintain the top-n most frequent words in a streaming fashion.
    
    - Initialize with n (default 10).
    - Call process(word) for each word in order.
    - Call top() to get the current top-n (word, count) pairs.
    """
    def __init__(self, n: int = 10):
        if n <= 0:
            raise ValueError("n must be a positive integer")
        self.n = n
        self._counts = Counter()

    def process(self, word: str) -> None:
        """
        Process one word and update frequency counts and top-n.
        Normalizes words to lowercase and ignores empty inputs.
        """
        if not word:
            return
        w = word.strip().lower()
        if w:
            self._counts[w] += 1

    def top(self) -> List[Tuple[str, int]]:
        """
        Return the current top-n words and their counts, most frequent first.
        """
        return self._counts.most_common(self.n)


if __name__ == "__main__":
    text = "MeerKAT operators monitor monitor monitor data with engineers and scientists in the control room"
    tw = TopWords(n=5)
    for token in text.split():
        tw.process(token)
    print("Top 5:", tw.top())
