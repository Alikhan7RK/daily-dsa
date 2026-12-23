"""LeetCode #101 — Symmetric Tree (Easy)

Return True if a binary tree is a mirror of itself around its center.

Idea (mirror recursion):
    The tree is symmetric when its left and right subtrees mirror each other.
    Two subtrees a and b mirror each other when both are empty, or when their
    roots have the same value, a's left mirrors b's right, and a's right
    mirrors b's left.

Complexity:
    Time  O(n) — each node is visited once.
    Space O(h) — recursion stack, h is the height of the tree.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_symmetric(root) -> bool:
    def mirror(a, b):
        if not a and not b:
            return True
        if not a or not b or a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)

    return mirror(root.left, root.right) if root else True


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
    assert is_symmetric(from_level([1, 2, 2, 3, 4, 4, 3])) is True
    assert is_symmetric(from_level([1, 2, 2, None, 3, None, 3])) is False
    assert is_symmetric(from_level([1])) is True
    assert is_symmetric(None) is True
    assert is_symmetric(from_level([1, 2, 3])) is False  # values differ
    assert is_symmetric(from_level([1, 2, 2, 2, None, 2])) is False  # shapes differ
    print("All tests passed.")
