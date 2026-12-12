
"""
Lab 2 — AI Unit Test Generation

Target module: validators.py

IMPORTANT:
Expected results are determined strictly from the business
specification in validators.py docstrings, NOT from the
current implementation.

Run:
    pytest -v tests_ai/test_validators.py
"""

import pytest

from validators import is_valid_email, password_strength


# ============================================================
# 1. IS_VALID_EMAIL() TESTS
# ============================================================

class TestIsValidEmail:
    """
    Specification:
    1. Exactly one '@' character must exist.
    2. At least one '.' must exist after '@'.
    3. The part before '@' must not be empty.
    4. The test.com domain must be rejected.
    5. Return True if all requirements are satisfied,
       otherwise return False.
    """

    # --------------------------------------------------------
    # POSITIVE TEST CASES
    # --------------------------------------------------------

    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "john@domain.org",
            "a@b.co",
            "student@university.edu",
        ],
    )
    def test_valid_email_returns_true(self, email):
        """
        Goal:
            Verify that emails satisfying all specified
            requirements are accepted.

        Input:
            Valid email addresses.

        Expected:
            True
        """
        assert is_valid_email(email) is True

    def test_email_with_short_local_part_returns_true(self):
        """
        Goal:
            Verify that a non-empty local part is accepted,
            even if it contains only one character.

        Input:
            a@example.com

        Expected:
            True
        """
        assert is_valid_email("a@example.com") is True

    def test_email_with_short_domain_returns_true(self):
        """
        Goal:
            Verify the minimum demonstrated domain structure
            containing a character, a dot and another character.

        Input:
            a@b.c

        Expected:
            True
        """
        assert is_valid_email("a@b.c") is True

    # --------------------------------------------------------
    # NEGATIVE TEST CASES
    # --------------------------------------------------------

    def test_email_without_at_symbol_returns_false(self):
        """
        Goal:
            Verify that an email without '@' is rejected.

        Input:
            userexample.com

        Expected:
            False
        """
        assert is_valid_email("userexample.com") is False

    def test_email_with_two_at_symbols_returns_false(self):
        """
        Goal:
            Verify that exactly one '@' is required.

        Input:
            user@@example.com

        Expected:
            False
        """
        assert is_valid_email("user@@example.com") is False

    def test_email_with_multiple_at_symbols_returns_false(self):
        """
        Goal:
            Verify that emails containing more than one '@'
            are rejected.

        Input:
            a@b@c.com

        Expected:
            False
        """
        assert is_valid_email("a@b@c.com") is False

    def test_email_with_empty_local_part_returns_false(self):
        """
        Goal:
            Verify that the part before '@' cannot be empty.

        Input:
            @example.com

        Expected:
            False
        """
        assert is_valid_email("@example.com") is False

    def test_email_without_dot_after_at_returns_false(self):
        """
        Goal:
            Verify that at least one '.' must exist
            after '@'.

        Input:
            user@example

        Expected:
            False
        """
        assert is_valid_email("user@example") is False

    def test_email_with_test_com_domain_returns_false(self):
        """
        Goal:
            Verify that the restricted test.com domain
            is rejected.

        Input:
            user@test.com

        Expected:
            False
        """
        assert is_valid_email("user@test.com") is False

    # --------------------------------------------------------
    # BOUNDARY TEST CASES
    # --------------------------------------------------------

    @pytest.mark.parametrize(
        "email",
        [
            "",
            "@",
            "a@",
            "@b.c",
        ],
    )
    def test_email_minimum_or_empty_input_returns_false(self, email):
        """
        Goal:
            Test empty and minimum-length email inputs.

        Input:
            Empty string and strings with missing required parts.

        Expected:
            False
        """
        assert is_valid_email(email) is False


# ============================================================
# 2. PASSWORD_STRENGTH() TESTS
# ============================================================

class TestPasswordStrength:
    """
    Specification:

    weak:
        Password length < 8.

    medium:
        Password length >= 8, but either a digit
        OR an alphabetic character is missing.

    strong:
        Password length >= 8, containing at least
        one digit AND at least one alphabetic character.
    """

    # --------------------------------------------------------
    # POSITIVE TEST CASES
    # --------------------------------------------------------

    def test_password_with_digit_and_letter_returns_strong(self):
        """
        Goal:
            Verify that a password containing at least one
            digit and one alphabetic character is strong.

        Input:
            password123

        Expected:
            strong
        """
        assert password_strength("password123") == "strong"

    def test_password_with_uppercase_letter_and_digit_returns_strong(self):
        """
        Goal:
            Verify that uppercase alphabetic characters
            satisfy the letter requirement.

        Input:
            Password1

        Expected:
            strong
        """
        assert password_strength("Password1") == "strong"

    def test_password_with_only_letters_returns_medium(self):
        """
        Goal:
            Verify that a password with sufficient length
            but without digits is medium.

        Input:
            abcdefgh

        Expected:
            medium
        """
        assert password_strength("abcdefgh") == "medium"

    def test_password_with_only_digits_returns_medium(self):
        """
        Goal:
            Verify that a password with sufficient length
            but without alphabetic characters is medium.

        Input:
            12345678

        Expected:
            medium
        """
        assert password_strength("12345678") == "medium"

    # --------------------------------------------------------
    # NEGATIVE TEST CASES
    # --------------------------------------------------------

    def test_short_password_returns_weak(self):
        """
        Goal:
            Verify that passwords shorter than 8 characters
            are classified as weak.

        Input:
            abc123

        Expected:
            weak
        """
        assert password_strength("abc123") == "weak"

    def test_short_password_with_both_digit_and_letter_returns_weak(self):
        """
        Goal:
            Verify that having both letters and digits
            does not override the minimum length requirement.

        Input:
            abc1234 (7 characters)

        Expected:
            weak
        """
        assert password_strength("abc1234") == "weak"

    # --------------------------------------------------------
    # BOUNDARY TEST CASES
    # --------------------------------------------------------

    def test_empty_password_returns_weak(self):
        """
        Goal:
            Verify the minimum boundary: zero characters.

        Input:
            ""

        Expected:
            weak
        """
        assert password_strength("") == "weak"

    def test_password_with_seven_characters_returns_weak(self):
        """
        Goal:
            Verify the upper boundary of the weak category.

        Input:
            abc1234 (7 characters)

        Expected:
            weak
        """
        assert password_strength("abc1234") == "weak"

    def test_password_with_exactly_eight_letters_returns_medium(self):
        """
        Goal:
            Verify the lower boundary (8 characters)
            when no digit exists.

        Input:
            abcdefgh

        Expected:
            medium
        """
        assert password_strength("abcdefgh") == "medium"

    def test_password_with_exactly_eight_digits_returns_medium(self):
        """
        Goal:
            Verify the lower boundary (8 characters)
            when no alphabetic character exists.

        Input:
            12345678

        Expected:
            medium
        """
        assert password_strength("12345678") == "medium"

    def test_password_with_exactly_eight_characters_and_letter_digit_returns_strong(self):
        """
        Goal:
            Verify the lower boundary (8 characters)
            when both required character types exist.

        Input:
            abcdefg1

        Expected:
            strong
        """
        assert password_strength("abcdefg1") == "strong"

    def test_password_with_nine_characters_and_letter_digit_returns_strong(self):
        """
        Goal:
            Verify that a password longer than the minimum
            with both required character types is strong.

        Input:
            abcdefg12

        Expected:
            strong
        """
        assert password_strength("abcdefg12") == "strong"

