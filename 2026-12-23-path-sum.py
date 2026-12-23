"""LeetCode #112 — Path Sum (Easy)

Return True if the tree has a root-to-leaf path whose values add up to
targetSum.

Idea (DFS with the remaining sum):
    Going down to a child, subtract the current node's value from the target.
    At a leaf, the path works exactly when the remaining sum equals the leaf's
    value. An empty tree has no paths, so it returns False.

Complexity:
    Time  O(n) — each node is visited at most once.
    Space O(h) — recursion stack, h is the height of the tree.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def has_path_sum(root, target_sum: int) -> bool:
    if not root:
        return False
    if not root.left and not root.right:
        return root.val == target_sum
    remaining = target_sum - root.val
    return has_path_sum(root.left, remaining) or has_path_sum(root.right, remaining)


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
    tree = from_level([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    assert has_path_sum(tree, 22) is True  # 5 -> 4 -> 11 -> 2
    assert has_path_sum(from_level([1, 2, 3]), 5) is False
    assert has_path_sum(None, 0) is False  # no paths in an empty tree
    assert has_path_sum(from_level([1, 2]), 1) is False  # root is not a leaf
    assert has_path_sum(from_level([-2, None, -3]), -5) is True
    print("All tests passed.")
