"""LeetCode #66 — Plus One (Easy)

A non-negative integer is given as a list of digits, most significant first.
Return the digits of that integer plus one.

Idea (carry from the right):
    Add one to the last digit. If it is below 9, it just grows and we are
    done. A 9 becomes 0 and the carry moves one digit left. If every digit was
    9 (e.g. 999), all of them turn into 0 and a new leading 1 is needed.

Complexity:
    Time  O(n) — at worst every digit is a 9.
    Space O(n) — for the returned copy (the input is not changed).
"""


def plus_one(digits: list[int]) -> list[int]:
    result = digits[:]
    for i in range(len(result) - 1, -1, -1):
        if result[i] < 9:
            result[i] += 1
            return result
        result[i] = 0
    return [1] + result


if __name__ == "__main__":
    assert plus_one([1, 2, 3]) == [1, 2, 4]
    assert plus_one([4, 3, 2, 1]) == [4, 3, 2, 2]
    assert plus_one([9]) == [1, 0]
    assert plus_one([9, 9, 9]) == [1, 0, 0, 0]  # carry all the way
    assert plus_one([1, 9]) == [2, 0]
    assert plus_one([0]) == [1]
    print("All tests passed.")
