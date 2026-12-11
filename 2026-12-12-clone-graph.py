"""LeetCode #133 — Clone Graph (Medium)

Given a node of a connected undirected graph, return a deep copy of the whole
graph.

Idea (BFS with an original-to-copy map):
    Keep a hash map from each original node to its copy. Run a BFS from the
    given node: the first time a neighbour is seen, create its copy and put it
    in the queue. For every edge, link the two copies using the map. The map
    also serves as the visited set, so cycles are not a problem.

Complexity:
    Time  O(V + E) — each node and each edge is processed a constant number
          of times.
    Space O(V) — the map and the queue.
"""

from collections import deque


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph(node):
    if not node:
        return None
    copies = {node: Node(node.val)}
    queue = deque([node])
    while queue:
        current = queue.popleft()
        for neighbor in current.neighbors:
            if neighbor not in copies:
                copies[neighbor] = Node(neighbor.val)
                queue.append(neighbor)
            copies[current].neighbors.append(copies[neighbor])
    return copies[node]


def from_adjacency(adj):
    """Build a graph from a LeetCode-style list: adj[i] = neighbours of node i + 1."""
    nodes = [Node(i + 1) for i in range(len(adj))]
    for node, neighbors in zip(nodes, adj):
        node.neighbors = [nodes[v - 1] for v in neighbors]
    return nodes[0] if nodes else None


def collect(node):
    """Return {val: node} for every node reachable from node."""
    found, stack = {}, [node]
    while stack:
        current = stack.pop()
        if current.val not in found:
            found[current.val] = current
            stack.extend(current.neighbors)
    return found


def is_deep_copy(adj) -> bool:
    """Clone the graph and check: same edges, and no node shared with the original."""
    original = from_adjacency(adj)
    old, new = collect(original), collect(clone_graph(original))
    cloned_adj = [[n.val for n in new[v].neighbors] for v in sorted(new)]
    return cloned_adj == adj and not set(old.values()) & set(new.values())


if __name__ == "__main__":
    assert is_deep_copy([[2, 4], [1, 3], [2, 4], [1, 3]])  # a cycle of four nodes
    assert is_deep_copy([[]])  # one node, no edges
    assert clone_graph(None) is None
    assert is_deep_copy([[2], [1]])
    assert is_deep_copy([[2, 3, 4], [1, 3, 4], [1, 2, 4], [1, 2, 3]])  # fully connected
    print("All tests passed.")
