import unittest
from mod_n_counter import ModNCounter
from traffic_light import TrafficLightController, STATES


class TestCounter(unittest.TestCase):
    def test_wraps(self):
        c = ModNCounter(4)
        seq = [c.value] + [c.tick() for _ in range(8)]
        self.assertEqual(seq, [0, 1, 2, 3, 0, 1, 2, 3, 0])

    def test_terminal(self):
        c = ModNCounter(3)
        flags = []
        for _ in range(6):
            flags.append(c.terminal)
            c.tick()
        self.assertEqual(flags, [False, False, True, False, False, True])

    def test_invalid_n(self):
        with self.assertRaises(ValueError):
            ModNCounter(0)


class TestController(unittest.TestCase):
    def test_full_cycle(self):
        c = TrafficLightController()
        seen = []
        for _ in range(sum(s[3] for s in STATES)):
            seen.append(c.lights)
            c.tick()
        self.assertEqual(seen[0], ("GREEN", "RED"))
        self.assertEqual(seen[10], ("YELLOW", "RED"))
        self.assertEqual(seen[13], ("RED", "GREEN"))
        self.assertEqual(seen[23], ("RED", "YELLOW"))
        self.assertEqual(c.lights, ("GREEN", "RED"))  # wrapped back to S0

    def test_never_both_green(self):
        c = TrafficLightController()
        for _ in range(200):
            self.assertNotEqual(c.lights, ("GREEN", "GREEN"))
            c.tick()

    def test_reset(self):
        c = TrafficLightController()
        for _ in range(15):
            c.tick()
        c.reset()
        self.assertEqual((c.state, c.counter.value), (0, 0))


if __name__ == "__main__":
    unittest.main()
