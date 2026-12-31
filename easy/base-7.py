# Idea: divide by 7 repeatedly; the remainders are the base-7 digits from last
# to first. Handle the sign separately and 0 as a special case.
# Time: O(log n), Space: O(log n)


def convert_to_base7(num: int) -> str:
    if num == 0:
        return "0"
    n, digits = abs(num), []
    while n:
        n, r = divmod(n, 7)
        digits.append(str(r))
    return ("-" if num < 0 else "") + "".join(reversed(digits))


if __name__ == "__main__":
    assert convert_to_base7(100) == "202"
    assert convert_to_base7(-7) == "-10"
    assert convert_to_base7(0) == "0"
    for n in range(-3000, 3000):
        assert int(convert_to_base7(n), 7) == n, n
    print("All tests passed.")
