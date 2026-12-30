# Idea: find the node by comparing. With one child, that child takes its place;
# with two, copy the smallest value of the right subtree and delete that one.
# Time: O(h), Space: O(h) for the recursion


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


def delete_node(root, key: int):
    if not root:
        return None
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    elif not root.left:
        return root.right
    elif not root.right:
        return root.left
    else:
        successor = root.right
        while successor.left:
            successor = successor.left
        root.val = successor.val
        root.right = delete_node(root.right, successor.val)
    return root


def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []


def insert(root, val):
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root


if __name__ == "__main__":
    import random

    assert inorder(delete_node(from_level([5, 3, 6, 2, 4, None, 7]), 3)) == [2, 4, 5, 6, 7]
    assert inorder(delete_node(from_level([5, 3, 6, 2, 4, None, 7]), 0)) == [2, 3, 4, 5, 6, 7]
    assert delete_node(None, 0) is None
    assert delete_node(from_level([1]), 1) is None
    rng = random.Random(450)
    for _ in range(300):
        values = rng.sample(range(30), rng.randint(1, 12))
        root = None
        for v in values:
            root = insert(root, v)
        key = rng.choice(values + [99])
        result = inorder(delete_node(root, key))
        assert result == sorted(v for v in values if v != key), (values, key)
    print("All tests passed.")
