"""LeetCode #543 — Diameter of Binary Tree (Easy)

Return the length of the longest path between any two nodes in a binary tree,
counted in edges. The path does not have to pass through the root.

Idea (DFS returning heights):
    The longest path that bends at a given node goes down its left side and
    down its right side, so its length is height(left) + height(right). One
    post-order DFS computes every subtree's height, and at each node checks
    that sum against the best so far. The answer is the largest such sum.

Complexity:
    Time  O(n) — every node is visited once.
    Space O(h) — recursion stack, h = tree height (O(n) worst case).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def diameter_of_binary_tree(root) -> int:
    best = 0

    def height(node) -> int:
        """Number of nodes on the longest downward path from node."""
        nonlocal best
        if not node:
            return 0
        left, right = height(node.left), height(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    height(root)
    return best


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
    assert diameter_of_binary_tree(from_level([1, 2, 3, 4, 5])) == 3
    assert diameter_of_binary_tree(from_level([1, 2])) == 1
    assert diameter_of_binary_tree(from_level([1])) == 0
    assert diameter_of_binary_tree(None) == 0
    # Longest path 6-4-2-5-7 (4 edges) skips the root; through the root is only 3:
    #        1
    #       /
    #      2
    #     / \
    #    4   5
    #   /     \
    #  6       7
    assert diameter_of_binary_tree(from_level([1, 2, None, 4, 5, 6, None, None, 7])) == 4
    print("All tests passed.")
