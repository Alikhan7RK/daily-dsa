"""LeetCode #404 — Sum of Left Leaves (Easy)

Return the sum of all leaves that are the left child of their parent.

Idea (DFS that knows if a node is a left child):
    A node cannot tell by itself whether it is a left child, so the parent
    passes that down. A leaf adds its value only when it was reached as a left
    child; every other node just adds up the results of its children.

Complexity:
    Time  O(n) — each node once.
    Space O(h) — recursion depth.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sum_of_left_leaves(root) -> int:
    def dfs(node, is_left):
        if not node:
            return 0
        if not node.left and not node.right:
            return node.val if is_left else 0
        return dfs(node.left, True) + dfs(node.right, False)

    return dfs(root, False)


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
    assert sum_of_left_leaves(from_level([3, 9, 20, None, None, 15, 7])) == 24  # 9 + 15
    assert sum_of_left_leaves(from_level([1])) == 0  # the root is not a left leaf
    assert sum_of_left_leaves(None) == 0
    assert sum_of_left_leaves(from_level([1, 2, 3, 4, 5])) == 4
    assert sum_of_left_leaves(from_level([1, None, 2])) == 0  # only a right leaf
    print("All tests passed.")
