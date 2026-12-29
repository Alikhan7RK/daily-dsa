# Idea: a node's tilt needs the sums of both subtrees, so compute sums
# bottom-up; while returning each sum, add |left - right| to the total.
# Time: O(n), Space: O(h) for the recursion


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


def find_tilt(root) -> int:
    total = 0

    def subtree_sum(node):
        nonlocal total
        if not node:
            return 0
        left, right = subtree_sum(node.left), subtree_sum(node.right)
        total += abs(left - right)
        return left + right + node.val

    subtree_sum(root)
    return total


if __name__ == "__main__":
    assert find_tilt(from_level([1, 2, 3])) == 1
    assert find_tilt(from_level([4, 2, 9, 3, 5, None, 7])) == 15
    assert find_tilt(from_level([21, 7, 14, 1, 1, 2, 2, 3, 3])) == 9
    assert find_tilt(None) == 0
    assert find_tilt(from_level([5])) == 0
    print("All tests passed.")
