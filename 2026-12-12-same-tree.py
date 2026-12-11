"""LeetCode #100 — Same Tree (Easy)

Return True if two binary trees have the same shape and the same values.

Idea (compare both trees in step):
    Walk the two trees together. If both nodes are missing they match; if only
    one is missing, or the values differ, the trees are not the same.
    Otherwise the trees match when their left sides match and their right
    sides match.

Complexity:
    Time  O(min(n, m)) — stops as soon as either tree runs out or differs.
    Space O(min(h1, h2)) — recursion stack, bounded by the shorter tree.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p, q) -> bool:
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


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
    assert is_same_tree(from_level([1, 2, 3]), from_level([1, 2, 3])) is True
    # Same values, different shape.
    assert is_same_tree(from_level([1, 2]), from_level([1, None, 2])) is False
    assert is_same_tree(from_level([1, 2, 1]), from_level([1, 1, 2])) is False
    assert is_same_tree(None, None) is True
    assert is_same_tree(from_level([1]), None) is False
    print("All tests passed.")
