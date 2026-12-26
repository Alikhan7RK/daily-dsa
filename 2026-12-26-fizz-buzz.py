"""LeetCode #412 — Fizz Buzz (Easy)

For 1..n return "Fizz" for multiples of 3, "Buzz" for multiples of 5,
"FizzBuzz" for multiples of both, and the number itself otherwise.

Idea (build the word from the divisors):
    Instead of a special case for 15, add "Fizz" when 3 divides i and "Buzz"
    when 5 divides i. Multiples of 15 get both, in the right order. If the
    word is still empty, use the number. Adding a new rule (say 7 -> "Bazz")
    would be one more line, not more combined cases.

Complexity:
    Time  O(n).
    Space O(1) — apart from the returned list.
"""


def fizz_buzz(n: int) -> list[str]:
    result = []
    for i in range(1, n + 1):
        word = ""
        if i % 3 == 0:
            word += "Fizz"
        if i % 5 == 0:
            word += "Buzz"
        result.append(word or str(i))
    return result


if __name__ == "__main__":
    assert fizz_buzz(3) == ["1", "2", "Fizz"]
    assert fizz_buzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizz_buzz(15)[-1] == "FizzBuzz"
    assert fizz_buzz(1) == ["1"]
    out = fizz_buzz(100)
    assert out.count("FizzBuzz") == 6 and out.count("Fizz") == 27 and out.count("Buzz") == 14
    print("All tests passed.")
