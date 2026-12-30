# Idea: a read pointer finds each run of equal characters; a write pointer puts
# the character and, if the run is longer than 1, its count's digits in place.
# Time: O(n), Space: O(1)


def compress(chars: list[str]) -> int:
    write = read = 0
    while read < len(chars):
        ch, start = chars[read], read
        while read < len(chars) and chars[read] == ch:
            read += 1
        chars[write] = ch
        write += 1
        if read - start > 1:
            for digit in str(read - start):
                chars[write] = digit
                write += 1
    return write


if __name__ == "__main__":
    from itertools import groupby

    chars = list("aabbccc")
    assert compress(chars) == 6 and chars[:6] == list("a2b2c3")
    chars = ["a"]
    assert compress(chars) == 1 and chars[:1] == ["a"]
    chars = list("a" + "b" * 12)
    assert compress(chars) == 4 and chars[:4] == list("ab12")  # two-digit count
    for s in ("aaabbaaa", "abc", "zzzzzzzzzzz", "abbbbbbbbbbbbc"):
        runs = [(k, len(list(g))) for k, g in groupby(s)]
        expected = "".join(k + (str(n) if n > 1 else "") for k, n in runs)
        chars = list(s)
        k = compress(chars)
        assert "".join(chars[:k]) == expected, s
    print("All tests passed.")
