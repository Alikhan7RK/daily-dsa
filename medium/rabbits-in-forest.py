# Idea: rabbits answering x form groups of x + 1 of the same colour. c rabbits
# with answer x need ceil(c / (x + 1)) groups, each of x + 1 rabbits.
# Time: O(n), Space: O(n)

from collections import Counter


def num_rabbits(answers: list[int]) -> int:
    total = 0
    for x, c in Counter(answers).items():
        groups = -(-c // (x + 1))
        total += groups * (x + 1)
    return total


if __name__ == "__main__":
    assert num_rabbits([1, 1, 2]) == 5
    assert num_rabbits([10, 10, 10]) == 11
    assert num_rabbits([0, 0, 1, 1, 1]) == 6  # three "1"s need two groups
    assert num_rabbits([]) == 0
    print("All tests passed.")
