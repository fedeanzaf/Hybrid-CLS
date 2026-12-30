"""Standard-library tests for the standalone educational example."""
import unittest

from examples.episodic_memory import EpisodicMemory


class EpisodicMemoryTests(unittest.TestCase):
    def test_capacity_bounds_recent_observations(self):
        memory = EpisodicMemory(capacity=2)
        for item in ("a", "b", "c"):
            memory.observe(item)
        self.assertEqual(memory.snapshot()["pending"], ["b", "c"])

    def test_consolidation_is_explicit_and_once_only(self):
        memory = EpisodicMemory()
        memory.observe("a")
        memory.observe("a")
        self.assertEqual(memory.snapshot()["consolidated"], {})
        self.assertEqual(memory.consolidate(), {"a": 2})
        self.assertEqual(memory.consolidate(), {})
        self.assertEqual(memory.snapshot()["consolidated"], {"a": 2})

    def test_snapshot_round_trip(self):
        original = EpisodicMemory(3)
        original.observe("a")
        original.consolidate()
        original.observe("b")
        rebuilt = EpisodicMemory.from_snapshot(original.snapshot())
        self.assertEqual(rebuilt.snapshot(), original.snapshot())
        rebuilt.observe("c")
        self.assertEqual(original.snapshot()["pending"], ["b"])

    def test_instances_are_isolated(self):
        first, second = EpisodicMemory(), EpisodicMemory()
        first.observe("private-to-first")
        self.assertEqual(second.snapshot()["pending"], [])

    def test_validation(self):
        for capacity in (0, -1, True):
            with self.assertRaises(ValueError):
                EpisodicMemory(capacity)
        memory = EpisodicMemory()
        with self.assertRaises(ValueError):
            memory.observe("")
        with self.assertRaises(ValueError):
            EpisodicMemory.from_snapshot({
                "capacity": 1, "pending": ["x", "y"], "consolidated": {}
            })


if __name__ == "__main__":
    unittest.main()
