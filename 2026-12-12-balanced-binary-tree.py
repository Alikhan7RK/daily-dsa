"""LeetCode #110 — Balanced Binary Tree (Easy)

Return True if, at every node, the heights of the left and right subtrees
differ by at most one.

Idea (DFS returning height, or -1 if unbalanced):
    Computing heights separately at each node would repeat work. Instead, one
    post-order DFS returns the height of a subtree, or -1 once it finds an
    unbalanced node. A -1 is passed straight up, so the tree is balanced
    exactly when the root's result is not -1.

Complexity:
    Time  O(n) — every node is visited at most once.
    Space O(h) — recursion stack, h = tree height (O(n) worst case).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_balanced(root) -> bool:
    def height(node) -> int:
        """Height of the subtree, or -1 if it is not balanced."""
        if not node:
            return 0
        left = height(node.left)
        if left == -1:
            return -1
        right = height(node.right)
        if right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return height(root) != -1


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
    assert is_balanced(from_level([3, 9, 20, None, None, 15, 7])) is True
    assert is_balanced(from_level([1, 2, 2, 3, 3, None, None, 4, 4])) is False
    assert is_balanced(None) is True
    assert is_balanced(from_level([1, None, 2, None, 3])) is False
    # Root heights are equal, but both children are unbalanced chains.
    assert is_balanced(from_level([1, 2, 2, 3, None, None, 3, 4, None, None, 4])) is False
    print("All tests passed.")
