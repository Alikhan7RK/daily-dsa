# Idea: for each node return (best if robbed, best if skipped). Robbing it means
# skipping both children; skipping it lets each child take its own best.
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


def rob(root) -> int:
    def best(node):
        if not node:
            return 0, 0
        left_rob, left_skip = best(node.left)
        right_rob, right_skip = best(node.right)
        robbed = node.val + left_skip + right_skip
        skipped = max(left_rob, left_skip) + max(right_rob, right_skip)
        return robbed, skipped

    return max(best(root))


if __name__ == "__main__":
    assert rob(from_level([3, 2, 3, None, 3, None, 1])) == 7  # 3 + 3 + 1
    assert rob(from_level([3, 4, 5, 1, 3, None, 1])) == 9  # 4 + 5
    assert rob(None) == 0
    assert rob(from_level([4, 1, None, 2, None, 3])) == 7  # 4 + 3, skipping two levels
    print("All tests passed.")
