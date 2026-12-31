# Idea: visit every node, and before adding its value to a set of seen values,
# check whether k minus that value is already there.
# Time: O(n), Space: O(n)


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


def find_target(root, k: int) -> bool:
    seen = set()
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        if k - node.val in seen:
            return True
        seen.add(node.val)
        stack.extend(child for child in (node.left, node.right) if child)
    return False


if __name__ == "__main__":
    tree = from_level([5, 3, 6, 2, 4, None, 7])
    assert find_target(tree, 9) is True
    assert find_target(tree, 28) is False
    assert find_target(from_level([1]), 2) is False  # cannot use one node twice
    assert find_target(from_level([2, 1, 3]), 4) is True
    values = [5, 3, 6, 2, 4, 7]
    for k in range(0, 16):
        expected = any(a + b == k for i, a in enumerate(values) for b in values[i + 1:])
        assert find_target(tree, k) == expected, k
    print("All tests passed.")
