# Idea: walk typed with a pointer into name: a letter either matches the next
# letter of name or repeats the previous typed letter; anything else fails.
# Time: O(n + m), Space: O(1)


def is_long_pressed_name(name: str, typed: str) -> bool:
    i = 0
    for j, ch in enumerate(typed):
        if i < len(name) and name[i] == ch:
            i += 1
        elif j == 0 or ch != typed[j - 1]:
            return False
    return i == len(name)


if __name__ == "__main__":
    assert is_long_pressed_name("alex", "aaleex") is True
    assert is_long_pressed_name("saeed", "ssaaedd") is False  # needs two e
    assert is_long_pressed_name("leelee", "lleeelee") is True
    assert is_long_pressed_name("alex", "alexxr") is False  # extra letter
    assert is_long_pressed_name("abc", "ab") is False
    print("All tests passed.")
