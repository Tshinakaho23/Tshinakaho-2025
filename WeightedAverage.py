from collections import deque
from math import sin, tau
from typing import List, Optional

class WeightedAverage:
    """
    Weighted sum average over the last n entries.
    Index 0 is the current entry, index i>0 are previous entries.
    
    y = (sum_i w[i] * x[i]) / n
    where n = len(w)
    """
    def __init__(self, w: List[float]):
        if not w or any(not isinstance(v, (int, float)) for v in w):
            raise ValueError("Weights must be a non-empty list of numbers")
        self.w = list(w)
        self.n = len(w)
        self.buf = deque([0.0] * self.n, maxlen=self.n)

    def process(self, x: float) -> float:
        """
        Insert the current sample at index 0 and compute the weighted sum average.
        Returns the filter output for the current state.
        """
        # index 0 is current: addleft makes buf[0] the newest
        self.buf.appendleft(float(x))
        # compute weighted sum average divided by n (as specified)
        acc = 0.0
        for i in range(self.n):
            acc += self.w[i] * self.buf[i]
        return acc / self.n


if __name__ == "__main__":
    # Demo: moving average with w = [1,1,...,1]
    n = 5
    w = [1.0] * n
    wa = WeightedAverage(w)

    # Generate one period of a sine wave (discrete samples)
    samples = []
    num_samples = 20
    for k in range(num_samples):
        # normalized sine over one period using tau = 2*pi
        x = sin(tau * (k / num_samples))
        samples.append(x)

    outputs = []
    for x in samples:
        y = wa.process(x)
        outputs.append(y)

    print("First n outputs (warmup):", outputs[:n])
    print("Later outputs (steady-state):", outputs[n: n+5])

    # Example case from prompt:
    # w = [5,4,3,2,1], x stream = [1,2,3,4,5] -> y for the fifth call should be 7.0
    wa2 = WeightedAverage([5,4,3,2,1])
    for v in [1,2,3,4,5]:
        res = wa2.process(v)
    print("Weighted example result:", res)  # expect 7.0
