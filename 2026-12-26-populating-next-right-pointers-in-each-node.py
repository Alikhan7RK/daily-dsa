"""LeetCode #116 — Populating Next Right Pointers in Each Node (Medium)

In a perfect binary tree, set each node's next pointer to the node on its
right in the same level (None for the last node of a level), using O(1)
extra space.

Idea (use the level above as a linked list):
    Once a level is connected, its next pointers form a linked list, which can
    be walked to connect the level below without a queue. For each node on
    the current level: its left child's next is its right child, and its
    right child's next is the left child of node.next. Then go down to the
    leftmost node of the next level.

Complexity:
    Time  O(n) — each node once.
    Space O(1) — no queue and no recursion.
"""


class Node:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


def connect(root):
    leftmost = root
    while leftmost and leftmost.left:
        node = leftmost
        while node:
            node.left.next = node.right
            if node.next:
                node.right.next = node.next.left
            node = node.next
        leftmost = leftmost.left
    return root


def perfect_tree(depth, start=1):
    """Perfect tree with values numbered in level order."""
    nodes = [Node(start + i) for i in range(2**depth - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node.left, node.right = nodes[2 * i + 1], nodes[2 * i + 2]
    return nodes[0] if nodes else None


def levels_by_next(root):
    """Read the tree back using only the leftmost path and next pointers."""
    out = []
    while root:
        level, node = [], root
        while node:
            level.append(node.val)
            node = node.next
        out.append(level)
        root = root.left
    return out


if __name__ == "__main__":
    assert levels_by_next(connect(perfect_tree(3))) == [[1], [2, 3], [4, 5, 6, 7]]
    assert connect(None) is None
    assert levels_by_next(connect(perfect_tree(1))) == [[1]]
    for depth in range(1, 7):
        levels = levels_by_next(connect(perfect_tree(depth)))
        assert [len(level) for level in levels] == [2**d for d in range(depth)]
        assert [v for level in levels for v in level] == list(range(1, 2**depth))
    print("All tests passed.")
