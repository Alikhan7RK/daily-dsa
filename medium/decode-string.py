# Idea: on "[" push the text built so far and the count before it, then start
# fresh; on "]" pop them and append the inner text repeated count times.
# Time: O(length of the output), Space: O(length of the output)


def decode_string(s: str) -> str:
    stack = []
    text, count = "", 0
    for ch in s:
        if ch.isdigit():
            count = count * 10 + int(ch)
        elif ch == "[":
            stack.append((text, count))
            text, count = "", 0
        elif ch == "]":
            prev_text, repeat = stack.pop()
            text = prev_text + text * repeat
        else:
            text += ch
    return text


if __name__ == "__main__":
    assert decode_string("3[a]2[bc]") == "aaabcbc"
    assert decode_string("3[a2[c]]") == "accaccacc"  # nested
    assert decode_string("2[abc]3[cd]ef") == "abcabccdcdcdef"
    assert decode_string("10[x]") == "x" * 10  # multi-digit count
    assert decode_string("abc") == "abc"
    print("All tests passed.")
