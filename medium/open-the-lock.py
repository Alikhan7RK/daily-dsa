# Idea: each of the 10,000 lock states is a node, and turning one wheel by one
# step is an edge. BFS from "0000" avoiding deadends finds the fewest turns.
# Time: O(10^4 * 8), Space: O(10^4)

from collections import deque


def open_lock(deadends: list[str], target: str) -> int:
    blocked = set(deadends)
    if "0000" in blocked:
        return -1
    seen = {"0000"}
    queue = deque([("0000", 0)])
    while queue:
        state, turns = queue.popleft()
        if state == target:
            return turns
        for i in range(4):
            digit = int(state[i])
            for step in (1, -1):
                nxt = state[:i] + str((digit + step) % 10) + state[i + 1:]
                if nxt not in seen and nxt not in blocked:
                    seen.add(nxt)
                    queue.append((nxt, turns + 1))
    return -1


if __name__ == "__main__":
    assert open_lock(["0201", "0101", "0102", "1212", "2002"], "0202") == 6
    assert open_lock(["8888"], "0009") == 1  # 0 -> 9 wraps around
    blocked = ["8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"]
    assert open_lock(blocked, "8888") == -1  # target surrounded
    assert open_lock(["0000"], "8888") == -1
    assert open_lock([], "0000") == 0
    assert open_lock([], "5555") == 20
    print("All tests passed.")
