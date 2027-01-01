# Idea: every trie node stores the sum of values of keys through it. Inserting
# adds the change (new value minus old) along the key's path; sum reads a node.
# Time: O(L) per insert and per sum, Space: O(total key length)


class MapSum:
    def __init__(self):
        self.root = {"sum": 0}
        self.values = {}

    def insert(self, key: str, val: int) -> None:
        delta = val - self.values.get(key, 0)
        self.values[key] = val
        node = self.root
        node["sum"] += delta
        for ch in key:
            node = node.setdefault(ch, {"sum": 0})
            node["sum"] += delta

    def sum(self, prefix: str) -> int:
        node = self.root
        for ch in prefix:
            if ch not in node:
                return 0
            node = node[ch]
        return node["sum"]


if __name__ == "__main__":
    import random

    m = MapSum()
    m.insert("apple", 3)
    assert m.sum("ap") == 3
    m.insert("app", 2)
    assert m.sum("ap") == 5
    m.insert("apple", 1)  # overwrite, not add
    assert m.sum("ap") == 3
    assert m.sum("b") == 0
    rng = random.Random(677)
    m, ref = MapSum(), {}
    for _ in range(1000):
        key = "".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))
        if rng.random() < 0.5:
            val = rng.randint(0, 9)
            m.insert(key, val)
            ref[key] = val
        else:
            assert m.sum(key) == sum(v for k, v in ref.items() if k.startswith(key))
    print("All tests passed.")
