# Idea: turning a 6 into a 9 helps most at the highest place, so change only
# the first 6 from the left; if there is none, the number is already best.
# Time: O(log n) digits, Space: O(log n)


def maximum69_number(num: int) -> int:
    return int(str(num).replace("6", "9", 1))


if __name__ == "__main__":
    assert maximum69_number(9669) == 9969
    assert maximum69_number(9996) == 9999
    assert maximum69_number(9999) == 9999
    assert maximum69_number(6) == 9
    assert maximum69_number(666) == 966
    print("All tests passed.")
