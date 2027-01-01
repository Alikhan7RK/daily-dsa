# Idea: compare with each node and go left or right as a search would; the new
# value goes into the first empty child slot on that path.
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


def insert_into_bst(root, val: int):
    new = TreeNode(val)
    if not root:
        return new
    node = root
    while True:
        if val < node.val:
            if not node.left:
                node.left = new
                return root
            node = node.left
        else:
            if not node.right:
                node.right = new
                return root
            node = node.right


def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []


if __name__ == "__main__":
    import random

    assert inorder(insert_into_bst(from_level([4, 2, 7, 1, 3]), 5)) == [1, 2, 3, 4, 5, 7]
    assert inorder(insert_into_bst(None, 5)) == [5]
    rng = random.Random(701)
    for _ in range(200):
        values = rng.sample(range(100), rng.randint(1, 20))
        root = None
        for v in values:
            root = insert_into_bst(root, v)
        assert inorder(root) == sorted(values), values
    print("All tests passed.")
