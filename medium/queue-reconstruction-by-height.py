# Idea: place people tallest first (ties: smaller k first) by inserting each at
# index k; shorter people inserted later never change who is in front of them.
# Time: O(n^2) for list inserts, Space: O(n)


def reconstruct_queue(people: list[list[int]]) -> list[list[int]]:
    queue = []
    for person in sorted(people, key=lambda p: (-p[0], p[1])):
        queue.insert(person[1], person)
    return queue


def valid(queue):
    return all(sum(q[0] >= h for q in queue[:i]) == k for i, (h, k) in enumerate(queue))


if __name__ == "__main__":
    import random

    assert reconstruct_queue([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]) == [
        [5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]
    ]
    assert reconstruct_queue([[6, 0], [5, 0], [4, 0], [3, 2], [2, 2], [1, 4]]) == [
        [4, 0], [5, 0], [2, 2], [3, 2], [1, 4], [6, 0]
    ]
    rng = random.Random(406)
    for _ in range(300):
        line = [[rng.randint(1, 6), 0] for _ in range(rng.randint(1, 8))]
        for i, person in enumerate(line):
            person[1] = sum(q[0] >= person[0] for q in line[:i])
        shuffled = line[:]
        rng.shuffle(shuffled)
        out = reconstruct_queue(shuffled)
        assert valid(out) and sorted(out) == sorted(line), line
    print("All tests passed.")
