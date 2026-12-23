"""LeetCode #199 — Binary Tree Right Side View (Medium)

Return the values you would see looking at the tree from the right side, top
to bottom.

Idea (BFS, rightmost node of each level):
    From the right you see exactly one node per level: the rightmost one.
    Traverse level by level with a queue, adding right children before left
    ones, and record the first node of each level. A left-side node shows up
    when nothing on its level is further right.

Complexity:
    Time  O(n) — each node is enqueued once.
    Space O(w) — w is the widest level held in the queue.
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def right_side_view(root) -> list[int]:
    if not root:
        return []
    view = []
    queue = deque([root])
    while queue:
        for i in range(len(queue)):
            node = queue.popleft()
            if i == 0:
                view.append(node.val)  # rightmost node of this level
            for child in (node.right, node.left):
                if child:
                    queue.append(child)
    return view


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


if __name__ == "__main__":
    assert right_side_view(from_level([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert right_side_view(from_level([1, None, 3])) == [1, 3]
    assert right_side_view(None) == []
    # The left branch is deeper, so its last node is visible from the right.
    assert right_side_view(from_level([1, 2, 3, 4])) == [1, 3, 4]
    assert right_side_view(from_level([1, 2])) == [1, 2]
    print("All tests passed.")
