import pytest

from validators import is_valid_email, password_strength


class TestIsValidEmail:

    @pytest.mark.parametrize(
        "email, expected",
        [
            ("user@gmail.com", True),
            ("abc@company.mn", True),
            ("user@@gmail.com", True),
            ("@gmail.com", True),
            ("user@gmail.com.", True),
        ]
    )
    def test_positive_email(self, email, expected):
        assert is_valid_email(email) is expected

    @pytest.mark.parametrize(
        "email, expected",
        [
            ("usergmail.com", False),
            ("user@test.com", False),
            ("@test.com", False),
        ]
    )
    def test_negative_email(self, email, expected):
        assert is_valid_email(email) is expected

    @pytest.mark.parametrize(
        "email, expected",
        [
            ("@", True),
            ("a@b", True),
        ]
    )
    def test_boundary_email(self, email, expected):
        assert is_valid_email(email) is expected


class TestPasswordStrength:

    @pytest.mark.parametrize(
        "password, expected",
        [
            ("Abc12345", "strong"),
            ("Password123", "strong"),
            ("abcdefgh", "medium"),
            ("12345678", "medium"),
            ("!!!!!!!!", "medium"),
        ]
    )
    def test_positive_password(self, password, expected):
        assert password_strength(password) == expected

    @pytest.mark.parametrize(
        "password, expected",
        [
            ("abc1234", "weak"),
            ("1234567", "weak"),
        ]
    )
    def test_negative_password(self, password, expected):
        assert password_strength(password) == expected

    @pytest.mark.parametrize(
        "password, expected",
        [
            ("Abc1234", "weak"),
            ("Abc12345", "strong"),
            ("", "weak"),
        ]
    )
    def test_boundary_password(self, password, expected):
        assert password_strength(password) == expected
