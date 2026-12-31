# Idea: do a BFS that adds the right child before the left one; the last node
# taken from the queue is then the leftmost node of the deepest level.
# Time: O(n), Space: O(w) for the widest level

from collections import deque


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


def find_bottom_left_value(root) -> int:
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node.right:
            queue.append(node.right)
        if node.left:
            queue.append(node.left)
    return node.val


if __name__ == "__main__":
    assert find_bottom_left_value(from_level([2, 1, 3])) == 1
    assert find_bottom_left_value(from_level([1, 2, 3, 4, None, 5, 6, None, None, 7])) == 7
    assert find_bottom_left_value(from_level([1])) == 1
    assert find_bottom_left_value(from_level([1, None, 2])) == 2  # deepest beats leftmost
    print("All tests passed.")
