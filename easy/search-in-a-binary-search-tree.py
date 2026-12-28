# Idea: in a BST everything left is smaller and everything right is larger,
# so compare with the current node and go down one side until found.
# Time: O(h), Space: O(1)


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


def search_bst(root, val: int):
    node = root
    while node and node.val != val:
        node = node.left if val < node.val else node.right
    return node


if __name__ == "__main__":
    tree = from_level([4, 2, 7, 1, 3])
    found = search_bst(tree, 2)
    assert found.val == 2 and found.left.val == 1 and found.right.val == 3
    assert search_bst(tree, 5) is None
    assert search_bst(tree, 4) is tree
    assert search_bst(None, 1) is None
    for v in (1, 3, 7):
        assert search_bst(tree, v).val == v
    print("All tests passed.")
