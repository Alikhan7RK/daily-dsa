# Idea: keep the stack an inorder walk would have: the path of left children.
# next() pops the smallest node, then pushes the left path of its right child.
# Time: O(1) amortized per call, Space: O(h)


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


class BSTIterator:
    def __init__(self, root):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()
        self._push_left(node.right)
        return node.val

    def has_next(self) -> bool:
        return bool(self.stack)


if __name__ == "__main__":
    it = BSTIterator(from_level([7, 3, 15, None, None, 9, 20]))
    out = []
    while it.has_next():
        out.append(it.next())
    assert out == [3, 7, 9, 15, 20]
    assert BSTIterator(None).has_next() is False
    it = BSTIterator(from_level([2, 1, 3]))
    assert [it.next(), it.next(), it.next(), it.has_next()] == [1, 2, 3, False]
    print("All tests passed.")
