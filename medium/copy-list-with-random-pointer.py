# Idea: first make a copy of every node and remember original -> copy in a
# dict; then a second pass sets each copy's next and random through the dict.
# Time: O(n), Space: O(n)


class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


def copy_random_list(head):
    copies = {None: None}
    node = head
    while node:
        copies[node] = Node(node.val)
        node = node.next
    node = head
    while node:
        copies[node].next = copies[node.next]
        copies[node].random = copies[node.random]
        node = node.next
    return copies[head]


def build(pairs):
    nodes = [Node(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        nodes[i].next = nodes[i + 1] if i + 1 < len(nodes) else None
        nodes[i].random = nodes[r] if r is not None else None
    return nodes[0] if nodes else None


def describe(head):
    nodes = []
    node = head
    while node:
        nodes.append(node)
        node = node.next
    index = {id(n): i for i, n in enumerate(nodes)}
    return [(n.val, index[id(n.random)] if n.random else None) for n in nodes], nodes


if __name__ == "__main__":
    for pairs in ([(7, None), (13, 0), (11, 4), (10, 2), (1, 0)], [(1, 1), (2, 1)], [], [(3, 0)]):
        original = build(pairs)
        copy = copy_random_list(original)
        shape, copy_nodes = describe(copy)
        assert shape == pairs, pairs
        _, orig_nodes = describe(original)
        assert not {id(n) for n in copy_nodes} & {id(n) for n in orig_nodes}  # deep copy
    print("All tests passed.")
