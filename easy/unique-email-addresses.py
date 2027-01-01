# Idea: in the local name, drop everything from "+" on and remove dots; the
# domain stays as it is. Count distinct normalised addresses with a set.
# Time: O(total length), Space: O(total length)


def num_unique_emails(emails: list[str]) -> int:
    seen = set()
    for email in emails:
        local, domain = email.split("@")
        local = local.split("+")[0].replace(".", "")
        seen.add(local + "@" + domain)
    return len(seen)


if __name__ == "__main__":
    assert num_unique_emails([
        "test.email+alex@leetcode.com",
        "test.e.mail+bob.cathy@leetcode.com",
        "testemail+david@lee.tcode.com",
    ]) == 2
    assert num_unique_emails(["a@leetcode.com", "b@leetcode.com", "c@leetcode.com"]) == 3
    assert num_unique_emails(["a.b@x.com", "ab@x.com", "ab+z@x.com"]) == 1
    print("All tests passed.")
