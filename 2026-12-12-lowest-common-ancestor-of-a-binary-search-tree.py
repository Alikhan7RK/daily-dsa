"""LeetCode #235 — Lowest Common Ancestor of a BST (Medium)

Given two nodes p and q of a binary search tree, return the deepest node that
has both of them in its subtree. A node counts as its own descendant.

Idea (walk down until the paths split):
    Start at the root. If both values are smaller than the current node, the
    answer is on the left; if both are larger, it is on the right. The first
    node where neither holds is the answer, because p and q are on different
    sides of it or one of them is the node itself.

Complexity:
    Time  O(h) — one step down per level, h = tree height.
    Space O(1) — a single pointer, no recursion.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def lowest_common_ancestor(root, p, q):
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left
        elif p.val > node.val and q.val > node.val:
            node = node.right
        else:
            return node
    return None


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


def find(root, val):
    """Return the BST node holding val."""
    while root and root.val != val:
        root = root.left if val < root.val else root.right
    return root


def lca_value(root, a, b):
    return lowest_common_ancestor(root, find(root, a), find(root, b)).val


if __name__ == "__main__":
    tree = from_level([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    assert lca_value(tree, 2, 8) == 6
    assert lca_value(tree, 2, 4) == 2  # one node is the ancestor of the other
    assert lca_value(tree, 5, 3) == 4  # order of p and q does not matter
    assert lca_value(tree, 7, 9) == 8
    assert lca_value(from_level([2, 1]), 2, 1) == 2
    print("All tests passed.")
