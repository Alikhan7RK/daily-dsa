# Idea: an inorder walk of a BST visits values in sorted order, and the
# smallest gap in a sorted list is always between two neighbours.
# Time: O(n), Space: O(h) for the stack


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


def get_minimum_difference(root) -> int:
    best = float("inf")
    prev = None
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if prev is not None:
            best = min(best, node.val - prev)
        prev = node.val
        node = node.right
    return best


if __name__ == "__main__":
    assert get_minimum_difference(from_level([4, 2, 6, 1, 3])) == 1
    assert get_minimum_difference(from_level([1, 0, 48, None, None, 12, 49])) == 1
    assert get_minimum_difference(from_level([5, 1, 9])) == 4
    assert get_minimum_difference(from_level([236, 104, 701, None, 227, None, 911])) == 9
    print("All tests passed.")
