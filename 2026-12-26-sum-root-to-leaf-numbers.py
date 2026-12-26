"""LeetCode #129 — Sum Root to Leaf Numbers (Medium)

Every node holds a digit 0-9, and each root-to-leaf path spells a number
(1 -> 2 -> 3 is 123). Return the sum of all these numbers.

Idea (DFS carrying the number so far):
    Going one level down appends a digit, which is current * 10 + digit. Pass
    that value down; at a leaf it is the complete number, so return it. Each
    inner node returns the sum of what its children return.

Complexity:
    Time  O(n) — each node once.
    Space O(h) — recursion depth.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sum_numbers(root) -> int:
    def dfs(node, current):
        if not node:
            return 0
        current = current * 10 + node.val
        if not node.left and not node.right:
            return current
        return dfs(node.left, current) + dfs(node.right, current)

    return dfs(root, 0)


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
    assert sum_numbers(from_level([1, 2, 3])) == 25  # 12 + 13
    assert sum_numbers(from_level([4, 9, 0, 5, 1])) == 1026  # 495 + 491 + 40
    assert sum_numbers(from_level([7])) == 7
    assert sum_numbers(from_level([1, 0])) == 10  # zero digits count
    assert sum_numbers(None) == 0
    print("All tests passed.")
