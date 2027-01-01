# Idea: add nodes inside [low, high]; a node below low cannot have anything in
# range on its left, and a node above high nothing on its right, so skip those.
# Time: O(n) worst case, Space: O(h) for the stack


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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


def range_sum_bst(root, low: int, high: int) -> int:
    total = 0
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        if low <= node.val <= high:
            total += node.val
        if node.left and node.val > low:
            stack.append(node.left)
        if node.right and node.val < high:
            stack.append(node.right)
    return total


if __name__ == "__main__":
    tree = from_level([10, 5, 15, 3, 7, None, 18])
    assert range_sum_bst(tree, 7, 15) == 32
    assert range_sum_bst(from_level([10, 5, 15, 3, 7, 13, 18, 1, None, 6]), 6, 10) == 23
    assert range_sum_bst(None, 1, 2) == 0
    values = [10, 5, 15, 3, 7, 18]
    for lo in range(0, 20):
        for hi in range(lo, 20):
            assert range_sum_bst(tree, lo, hi) == sum(v for v in values if lo <= v <= hi)
    print("All tests passed.")
