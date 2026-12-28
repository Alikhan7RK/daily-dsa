# Idea: digit i of num1 times digit j of num2 lands in positions i + j and
# i + j + 1 of the result. Add every product there, carrying as you go.
# Time: O(m * n), Space: O(m + n)


def multiply(num1: str, num2: str) -> str:
    result = [0] * (len(num1) + len(num2))
    for i in range(len(num1) - 1, -1, -1):
        for j in range(len(num2) - 1, -1, -1):
            total = int(num1[i]) * int(num2[j]) + result[i + j + 1]
            result[i + j + 1] = total % 10
            result[i + j] += total // 10
    text = "".join(map(str, result)).lstrip("0")
    return text or "0"


if __name__ == "__main__":
    import random

    assert multiply("2", "3") == "6"
    assert multiply("123", "456") == "56088"
    assert multiply("0", "9999") == "0"
    assert multiply("99", "99") == "9801"
    rng = random.Random(43)
    for _ in range(300):
        a, b = rng.randint(0, 10**12), rng.randint(0, 10**9)
        assert multiply(str(a), str(b)) == str(a * b), (a, b)
    print("All tests passed.")
