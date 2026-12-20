from auth import is_strong_password, can_login


def test_accepts_exactly_minimum_length():
    assert is_strong_password("abcdef12") is True


def test_accepts_longer_password():
    assert is_strong_password("abcdefgh123") is True


def test_rejects_too_short():
    assert is_strong_password("abc123") is False


def test_requires_a_digit():
    assert is_strong_password("abcdefghij") is False


def test_login_matches():
    users = {"asha": "hunter2abc"}
    assert can_login("asha", "hunter2abc", users) is True
    assert can_login("asha", "wrong", users) is False
