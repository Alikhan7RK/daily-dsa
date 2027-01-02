# Idea: a visit to a.b.c also counts for b.c and c, so add the count to every
# dot-separated suffix of the domain.
# Time: O(total length), Space: O(number of subdomains)

from collections import Counter


def subdomain_visits(cpdomains: list[str]) -> list[str]:
    counts = Counter()
    for entry in cpdomains:
        count, domain = entry.split()
        parts = domain.split(".")
        for i in range(len(parts)):
            counts[".".join(parts[i:])] += int(count)
    return [f"{c} {d}" for d, c in counts.items()]


if __name__ == "__main__":
    assert sorted(subdomain_visits(["9001 discuss.leetcode.com"])) == sorted(
        ["9001 leetcode.com", "9001 discuss.leetcode.com", "9001 com"]
    )
    entries = ["900 google.mail.com", "50 yahoo.com", "1 intel.mail.com", "5 wiki.org"]
    out = subdomain_visits(entries)
    assert sorted(out) == sorted([
        "901 mail.com", "50 yahoo.com", "900 google.mail.com", "5 wiki.org",
        "5 org", "1 intel.mail.com", "951 com",
    ])
    print("All tests passed.")
