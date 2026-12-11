from login import login

def test_valid_login():
    assert login("admin", "1234") == "Login successful"

def test_wrong_password():
    assert login("admin", "wrong") == "Invalid credentials"

def test_wrong_username():
    assert login("blabla", "1234") == "Invalid credentials"

def test_empty_credentials():
    assert login("", "") == "Invalid credentials"

import pytest

@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("admin", "1234", "Login successful"),
        ("admin", "wrong", "Invalid credentials"),
        ("momo", "1234", "Invalid credentials"),
        ("", "", "Invalid credentials"),
    ]
)
def test_login_cases(username, password, expected):
    assert login(username, password) == expected