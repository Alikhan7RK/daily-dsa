# Idea: park each word under the next letter it needs. Reading s once, each
# letter wakes its waiting words and moves them to their next needed letter.
# Time: O(len(s) + total word length), Space: O(number of words)

from collections import defaultdict


def num_matching_subseq(s: str, words: list[str]) -> int:
    waiting = defaultdict(list)
    for w in words:
        waiting[w[0]].append((w, 0))
    matched = 0
    for ch in s:
        ready, waiting[ch] = waiting[ch], []
        for w, i in ready:
            if i + 1 == len(w):
                matched += 1
            else:
                waiting[w[i + 1]].append((w, i + 1))
    return matched


def is_subsequence(w, s):
    it = iter(s)
    return all(ch in it for ch in w)


if __name__ == "__main__":
    import random

    assert num_matching_subseq("abcde", ["a", "bb", "acd", "ace"]) == 3
    assert num_matching_subseq("dsahjpjauf", ["ahjpjau", "ja", "ahbwzgqnuk", "tnmlanowax"]) == 2
    rng = random.Random(792)
    for _ in range(200):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        words = ["".join(rng.choice("abc") for _ in range(rng.randint(1, 4))) for _ in range(6)]
        assert num_matching_subseq(s, words) == sum(is_subsequence(w, s) for w in words)
    print("All tests passed.")
