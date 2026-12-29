# Idea: visit the nodes inorder (sorted) and hang each one as the right child
# of the previous one, clearing its left link. A dummy node starts the chain.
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


def increasing_bst(root):
    dummy = tail = TreeNode()
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        node.left = None
        tail.right = node
        tail = node
        node = node.right
    return dummy.right


def chain(node):
    out = []
    while node:
        assert node.left is None
        out.append(node.val)
        node = node.right
    return out


if __name__ == "__main__":
    tree = from_level([5, 3, 6, 2, 4, None, 8, 1, None, None, None, 7, 9])
    assert chain(increasing_bst(tree)) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert chain(increasing_bst(from_level([5, 1, 7]))) == [1, 5, 7]
    assert chain(increasing_bst(from_level([1]))) == [1]
    print("All tests passed.")
