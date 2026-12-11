"""Traffic-light controller (2-way intersection) built on a mod-N counter.

FSM states: S0 NS green | S1 NS yellow | S2 EW green | S3 EW yellow
The counter counts the ticks spent in the current state. When it reaches
its terminal count, the FSM moves to the next state and the counter resets.
"""
from mod_n_counter import ModNCounter

# state: (name, NS light, EW light, duration N in ticks)
STATES = [
    ("S0", "GREEN",  "RED",    10),
    ("S1", "YELLOW", "RED",     3),
    ("S2", "RED",    "GREEN",  10),
    ("S3", "RED",    "YELLOW",  3),
]


class TrafficLightController:
    def __init__(self):
        self.reset()

    def reset(self) -> None:
        self.state = 0
        self.counter = ModNCounter(STATES[0][3])

    @property
    def lights(self):
        _, ns, ew, _ = STATES[self.state]
        return ns, ew

    def tick(self) -> None:
        """One clock edge."""
        if self.counter.terminal:
            self.state = (self.state + 1) % len(STATES)
            self.counter = ModNCounter(STATES[self.state][3])
        else:
            self.counter.tick()


def simulate(ticks: int = 52) -> None:
    c = TrafficLightController()
    print(f"{'tick':>4} | {'state':<5} | {'count':>5} | {'NS':<6} | EW")
    print("-" * 38)
    for t in range(ticks):
        ns, ew = c.lights
        print(f"{t:>4} | S{c.state:<4} | {c.counter.value:>5} | {ns:<6} | {ew}")
        c.tick()


if __name__ == "__main__":
    simulate()
