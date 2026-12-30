# Idea: keep the values in a list (random.choice is O(1)) and value -> index in
# a dict. To remove, move the last value into the removed slot, then pop.
# Time: O(1) average per operation, Space: O(n)

import random


class RandomizedSet:
    def __init__(self):
        self.values = []
        self.index = {}

    def insert(self, val: int) -> bool:
        if val in self.index:
            return False
        self.index[val] = len(self.values)
        self.values.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.index:
            return False
        i, last = self.index[val], self.values[-1]
        self.values[i] = last
        self.index[last] = i
        self.values.pop()
        del self.index[val]
        return True

    def get_random(self) -> int:
        return random.choice(self.values)


if __name__ == "__main__":
    rs = RandomizedSet()
    assert rs.insert(1) is True
    assert rs.remove(2) is False
    assert rs.insert(2) is True
    assert rs.get_random() in (1, 2)
    assert rs.remove(1) is True
    assert rs.insert(2) is False
    assert rs.get_random() == 2
    rng = random.Random(380)
    rs, ref = RandomizedSet(), set()
    for _ in range(3000):
        v = rng.randint(0, 20)
        if rng.random() < 0.5:
            assert rs.insert(v) == (v not in ref)
            ref.add(v)
        else:
            assert rs.remove(v) == (v in ref)
            ref.discard(v)
        assert set(rs.values) == ref and len(rs.values) == len(ref)
        if ref:
            assert rs.get_random() in ref
    print("All tests passed.")
