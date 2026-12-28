# Idea: list the leaves of each tree from left to right with a DFS (left child
# first), then compare the two lists.
# Time: O(n + m), Space: O(n + m) for the leaf lists and recursion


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


def leaves(node):
    if not node:
        return []
    if not node.left and not node.right:
        return [node.val]
    return leaves(node.left) + leaves(node.right)


def leaf_similar(root1, root2) -> bool:
    return leaves(root1) == leaves(root2)


if __name__ == "__main__":
    a = from_level([3, 5, 1, 6, 2, 9, 8, None, None, 7, 4])
    b = from_level([3, 5, 1, 6, 7, 4, 2, None, None, None, None, None, None, 9, 8])
    assert leaf_similar(a, b) is True
    assert leaf_similar(from_level([1, 2, 3]), from_level([1, 3, 2])) is False  # order counts
    assert leaf_similar(from_level([1]), from_level([1])) is True
    assert leaf_similar(from_level([1, 2]), from_level([2, None, 2])) is True
    print("All tests passed.")
