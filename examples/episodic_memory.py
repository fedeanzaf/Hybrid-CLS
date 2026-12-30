"""Standalone educational example of bounded episodic memory.

This example is independent of the experimental Hybrid CLS runtime.
It uses only Python's standard library and does not implement neural training.
"""
from collections import Counter, deque
from dataclasses import dataclass, field


@dataclass
class EpisodicMemory:
    """Bounded observations with an explicit consolidation operation."""

    capacity: int = 8
    _episodes: deque = field(default_factory=deque, init=False, repr=False)
    _consolidated: Counter = field(default_factory=Counter, init=False, repr=False)

    def __post_init__(self):
        if not isinstance(self.capacity, int) or isinstance(self.capacity, bool) or self.capacity < 1:
            raise ValueError("capacity must be a positive integer")
        self._episodes = deque(maxlen=self.capacity)

    def observe(self, item: str) -> None:
        if not isinstance(item, str) or not item:
            raise ValueError("item must be a non-empty string")
        self._episodes.append(item)

    def consolidate(self) -> dict[str, int]:
        """Aggregate the currently retained episodes, consuming them once."""
        counts = Counter(self._episodes)
        self._consolidated.update(counts)
        self._episodes.clear()
        return dict(counts)

    def snapshot(self) -> dict:
        return {
            "capacity": self.capacity,
            "pending": list(self._episodes),
            "consolidated": dict(sorted(self._consolidated.items())),
        }

    @classmethod
    def from_snapshot(cls, data: dict) -> "EpisodicMemory":
        if not isinstance(data, dict):
            raise ValueError("snapshot must be a mapping")
        memory = cls(data["capacity"])
        pending = data["pending"]
        consolidated = data["consolidated"]
        if not isinstance(pending, list) or len(pending) > memory.capacity:
            raise ValueError("invalid pending episodes")
        if not isinstance(consolidated, dict):
            raise ValueError("invalid consolidated counts")
        for item in pending:
            memory.observe(item)
        for key, count in consolidated.items():
            if not isinstance(key, str) or not key or not isinstance(count, int) or isinstance(count, bool) or count < 0:
                raise ValueError("invalid consolidated count")
            memory._consolidated[key] = count
        return memory


if __name__ == "__main__":
    memory = EpisodicMemory(capacity=3)
    for observation in ("red", "blue", "red", "green"):
        memory.observe(observation)
    print("Before consolidation:", memory.snapshot())
    memory.consolidate()
    print("After consolidation:", memory.snapshot())
