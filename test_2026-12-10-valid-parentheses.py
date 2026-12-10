"""Edge-case tests for Day 1 — Valid Parentheses.

Run with:  python test_2026-12-10-valid-parentheses.py
(The test_* functions are also picked up by pytest if you have it.)
"""

import importlib.util
from pathlib import Path

# The solution file name starts with a date and contains hyphens, so it can't
# be imported with a normal `import` statement; load it by path instead.
_path = Path(__file__).with_name("2026-12-10-valid-parentheses.py")
_spec = importlib.util.spec_from_file_location("valid_parentheses", _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
is_valid = _mod.is_valid


def test_empty_string():
    assert is_valid("")


def test_single_bracket():
    for ch in "()[]{}":
        assert not is_valid(ch), ch


def test_only_opening():
    assert not is_valid("(((")
    assert not is_valid("([{")


def test_only_closing():
    assert not is_valid(")))")
    assert not is_valid("}])")


def test_wrong_order():
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid(")(")


def test_nested():
    assert is_valid("{[()]}")
    assert is_valid("(([]){})")


def test_long_valid():
    s = "({[" * 10_000 + "]})" * 10_000
    assert is_valid(s)
    assert not is_valid(s + "(")


if __name__ == "__main__":
    tests = [f for name, f in sorted(globals().items()) if name.startswith("test_")]
    for t in tests:
        t()
    print(f"All {len(tests)} tests passed.")
