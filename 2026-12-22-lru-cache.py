"""LeetCode #146 — LRU Cache (Medium)

Design a cache with a fixed capacity. get(key) returns the value or -1, and
put(key, value) inserts or updates. When the cache is over capacity, the least
recently used key is evicted. Both operations must run in O(1).

Idea (hash map + doubly linked list):
    The list keeps the entries in order of use, oldest first, and the map gives
    direct access to the node of any key. Every get or put moves the node to the
    newest end, which takes a few pointer changes in a doubly linked list. The
    node to evict is always the first one.

Complexity:
    Time  O(1) — for both get and put.
    Space O(capacity) — one node and one map entry per key.
"""


class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {}
        self.oldest = Node()  # sentinels: real nodes sit between them
        self.newest = Node()
        self.oldest.next = self.newest
        self.newest.prev = self.oldest

    def _remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append(self, node: Node) -> None:
        """Insert node at the most recently used end."""
        last = self.newest.prev
        last.next = node
        node.prev = last
        node.next = self.newest
        self.newest.prev = node

    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self._remove(node)
        self._append(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self._remove(self.nodes[key])
        node = Node(key, value)
        self.nodes[key] = node
        self._append(node)
        if len(self.nodes) > self.capacity:
            lru = self.oldest.next
            self._remove(lru)
            del self.nodes[lru.key]


if __name__ == "__main__":
    cache = LRUCache(2)
    assert cache.get(1) == -1  # empty cache
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1  # 1 is now newer than 2
    cache.put(3, 3)
    assert [cache.get(k) for k in (1, 2, 3)] == [1, -1, 3]  # 2 was evicted

    # Updating an existing key refreshes it and does not evict anything.
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    assert [cache.get(k) for k in (1, 2, 3)] == [10, -1, 3]

    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)
    assert [cache.get(1), cache.get(2)] == [-1, 2]
    print("All tests passed.")
