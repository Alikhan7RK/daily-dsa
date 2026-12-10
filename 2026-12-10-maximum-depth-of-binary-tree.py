"""LeetCode #104 — Maximum Depth of Binary Tree (Easy)

Return the number of nodes on the longest path from the root down to a leaf.

Idea (recursion / DFS):
    An empty tree has depth 0. Otherwise the depth is 1 (this node) plus the
    deeper of its two subtrees. Recursion computes that bottom-up.

Complexity:
    Time  O(n) — every node is visited once.
    Space O(h) — recursion stack, h = tree height (O(n) worst case).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root) -> int:
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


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
    assert max_depth(from_level([3, 9, 20, None, None, 15, 7])) == 3
    assert max_depth(from_level([1, None, 2])) == 2
    assert max_depth(None) == 0
    assert max_depth(from_level([0])) == 1
    assert max_depth(from_level([1, 2, None, 3, None, 4])) == 4
    print("All tests passed.")
