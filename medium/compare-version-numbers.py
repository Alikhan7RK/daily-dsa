# Idea: split both versions on "." and compare the parts as integers (so
# "01" == "1"), treating missing parts of the shorter version as 0.
# Time: O(n + m), Space: O(n + m)

from itertools import zip_longest


def compare_version(version1: str, version2: str) -> int:
    parts1 = map(int, version1.split("."))
    parts2 = map(int, version2.split("."))
    for a, b in zip_longest(parts1, parts2, fillvalue=0):
        if a != b:
            return 1 if a > b else -1
    return 0


if __name__ == "__main__":
    assert compare_version("1.2", "1.10") == -1  # 2 < 10 as numbers
    assert compare_version("1.01", "1.001") == 0  # leading zeros ignored
    assert compare_version("1.0", "1.0.0.0") == 0  # missing parts are 0
    assert compare_version("0.1", "1.1") == -1
    assert compare_version("1.0.1", "1") == 1
    print("All tests passed.")
