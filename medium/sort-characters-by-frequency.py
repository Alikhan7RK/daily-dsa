# Idea: count each character, bucket characters by their count, and read the
# buckets from the highest count down, writing each character count times.
# Time: O(n), Space: O(n)

from collections import Counter


def frequency_sort(s: str) -> str:
    buckets = [[] for _ in range(len(s) + 1)]
    for ch, count in Counter(s).items():
        buckets[count].append(ch)
    parts = []
    for count in range(len(s), 0, -1):
        for ch in buckets[count]:
            parts.append(ch * count)
    return "".join(parts)


def valid(s, out):
    if sorted(s) != sorted(out):
        return False
    counts = [Counter(s)[ch] for ch in out]
    blocks = [out[i] for i in range(len(out)) if i == 0 or out[i] != out[i - 1]]
    return counts == sorted(counts, reverse=True) and len(blocks) == len(set(out))


if __name__ == "__main__":
    import random

    assert frequency_sort("tree") in ("eert", "eetr")
    assert frequency_sort("cccaaa") in ("cccaaa", "aaaccc")
    assert frequency_sort("Aabb") in ("bbAa", "bbaA")  # case matters
    rng = random.Random(451)
    for _ in range(300):
        s = "".join(rng.choice("abcdA1") for _ in range(rng.randint(1, 15)))
        assert valid(s, frequency_sort(s)), s
    print("All tests passed.")
