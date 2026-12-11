"""LeetCode #98 — Validate Binary Search Tree (Medium)

Return True if a binary tree is a valid BST: every value in a node's left
subtree is strictly smaller, and every value in its right subtree is strictly
larger.

Idea (pass down an allowed range):
    Checking only a node against its children misses violations deeper down.
    Instead, each node gets an open range (low, high) its value must lie in.
    Going left lowers the upper bound to the current value, and going right
    raises the lower bound to it.

Complexity:
    Time  O(n) — every node is visited at most once.
    Space O(h) — recursion stack, h = tree height (O(n) worst case).
"""

from math import inf


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root, low=-inf, high=inf) -> bool:
    if not root:
        return True
    if not low < root.val < high:
        return False
    return is_valid_bst(root.left, low, root.val) and is_valid_bst(root.right, root.val, high)


def from_level(vals):
    """Build a tree from a LeetCode-style level-order list (None = missing)."""
    if not vals:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


if __name__ == "__main__":
    assert is_valid_bst(from_level([2, 1, 3])) is True
    assert is_valid_bst(from_level([5, 1, 4, None, None, 3, 6])) is False
    # 3 is fine under its parent 6, but it sits in the right subtree of 5.
    assert is_valid_bst(from_level([5, 4, 6, None, None, 3, 7])) is False
    assert is_valid_bst(from_level([2, 2])) is False  # duplicates are not allowed
    assert is_valid_bst(None) is True
    print("All tests passed.")
