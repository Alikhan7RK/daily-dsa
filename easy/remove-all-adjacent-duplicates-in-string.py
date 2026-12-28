# Idea: keep the surviving characters on a stack; a character equal to the top
# cancels with it (pop), otherwise it is pushed. Removals can chain this way.
# Time: O(n), Space: O(n)


def remove_duplicates(s: str) -> str:
    stack = []
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)


if __name__ == "__main__":
    assert remove_duplicates("abbaca") == "ca"
    assert remove_duplicates("azxxzy") == "ay"  # removing xx makes zz adjacent
    assert remove_duplicates("aa") == ""
    assert remove_duplicates("abc") == "abc"
    assert remove_duplicates("aaa") == "a"
    print("All tests passed.")
