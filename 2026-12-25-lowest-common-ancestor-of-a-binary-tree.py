"""LeetCode #236 — Lowest Common Ancestor of a Binary Tree (Medium)

Return the lowest node that has both p and q as descendants (a node counts
as a descendant of itself). This is a plain binary tree, not a search tree.

Idea (post-order search):
    Ask each subtree: "do you contain p or q?" and return the node found, or
    None. If p is in one subtree of a node and q in the other, that node is
    the lowest common ancestor. If only one side returns something, pass it
    up: it is either p or q itself, or an ancestor already found deeper. A
    node equal to p or q returns itself right away, which also covers p being
    an ancestor of q.

Complexity:
    Time  O(n) — each node is visited at most once.
    Space O(h) — recursion stack, h is the height of the tree.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right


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
    if root is None or root.val == val:
        return root
    return find(root.left, val) or find(root.right, val)


def lca_value(root, a, b):
    return lowest_common_ancestor(root, find(root, a), find(root, b)).val


if __name__ == "__main__":
    tree = from_level([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    assert lca_value(tree, 5, 1) == 3
    assert lca_value(tree, 5, 4) == 5  # a node can be its own ancestor
    assert lca_value(tree, 7, 8) == 3
    assert lca_value(tree, 6, 4) == 5
    assert lca_value(tree, 7, 4) == 2
    assert lca_value(from_level([1, 2]), 1, 2) == 1
    print("All tests passed.")
