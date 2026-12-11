"""Mod-N counter: counts 0..N-1 and wraps to 0."""


class ModNCounter:
    def __init__(self, n: int):
        if n < 1:
            raise ValueError("N must be >= 1")
        self.n = n
        self.value = 0

    @property
    def terminal(self) -> bool:
        """True when the counter is at its last count (N-1)."""
        return self.value == self.n - 1

    def reset(self) -> None:
        self.value = 0

    def tick(self) -> int:
        self.value = (self.value + 1) % self.n
        return self.value
