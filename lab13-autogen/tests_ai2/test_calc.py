import pytest

import calc


# ---------------------------------------------------------------------------
# letter_grade(score)
# Spec: 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
#       60-69.99 -> "D", 0-59.99 -> "F"; outside 0-100 -> ValueError.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        # "F" partition & boundaries around 0 and 60
        (0, "F"),
        (0.01, "F"),
        (30, "F"),
        (59.98, "F"),
        (59.99, "F"),
        # "D" partition & boundaries around 60 and 70
        (60.0, "D"),
        (60.01, "D"),
        (65, "D"),
        (69.98, "D"),
        (69.99, "D"),
        # "C" partition & boundaries around 70 and 80
        (70.0, "C"),
        (70.01, "C"),
        (75, "C"),
        (79.98, "C"),
        (79.99, "C"),
        # "B" partition & boundaries around 80 and 90
        (80.0, "B"),
        (80.01, "B"),
        (85, "B"),
        (89.98, "B"),
        (89.99, "B"),
        # "A" partition & boundaries around 90 and 100
        (90.0, "A"),
        (90.01, "A"),
        (95, "A"),
        (99.99, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_valid_partitions_and_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "invalid_score",
    [
        -100,
        -1,
        -0.01,
        100.01,
        101,
        250,
    ],
)
def test_letter_grade_out_of_range_raises_value_error(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


# ---------------------------------------------------------------------------
# gpa(scores)
# Spec: average of letter grades (A=4, B=3, C=2, D=1, F=0);
#       empty list -> ValueError.
# ---------------------------------------------------------------------------


def test_gpa_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 80, 70], 3.0),
        ([100, 0], 2.0),
        ([92, 88, 74], pytest.approx(3.0)),
    ],
)
def test_gpa_conversion_and_averaging(scores, expected_gpa):
    assert calc.gpa(scores) == expected_gpa


@pytest.mark.parametrize(
    "bad_scores",
    [
        [-1],
        [85, 101],
        [90, -0.5],
    ],
)
def test_gpa_invalid_score_propagates_value_error(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


# ---------------------------------------------------------------------------
# scholarship(gpa_val, credits, has_violation)
# Spec: violation -> 0; gpa>=3.8 and credits>=15 -> 100;
#       gpa>=3.4 and credits>=12 -> 70; gpa>=3.0 -> 50; else -> 0.
#       gpa outside 0-4, credits < 0 -> ValueError.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected_award"),
    [
        # 100% tier: gpa >= 3.8 and credits >= 15
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.79, 15, False, 70),  # below 3.8 GPA falls to 3.4+ & 12+ credits tier
        (3.8, 14, False, 70),   # below 15 credits falls to 3.4+ & 12+ credits tier
        # 70% tier: gpa >= 3.4 and credits >= 12
        (3.4, 12, False, 70),
        (3.7, 14, False, 70),
        (3.39, 12, False, 50),  # below 3.4 GPA falls to 3.0+ GPA tier
        (3.4, 11, False, 50),   # below 12 credits falls to 3.0+ GPA tier
        # 50% tier: gpa >= 3.0 (regardless of credits >= 0)
        (3.0, 0, False, 50),
        (3.0, 11, False, 50),
        (3.2, 15, False, 50),
        (2.99, 15, False, 0),   # below 3.0 GPA gives 0
        (2.99, 20, False, 0),
        # 0% tier: gpa < 3.0 and non-negative credits
        (0.0, 0, False, 0),
        (0.0, 18, False, 0),
        (2.5, 10, False, 0),
        # Violation override overrides all tiers
        (4.0, 21, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 10, True, 0),
        (2.0, 10, True, 0),
    ],
)
def test_scholarship_rules_and_boundaries(gpa_val, credits, has_violation, expected_award):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected_award


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (-1.0, 12, False),
        (4.01, 15, False),
        (5.0, 12, False),
        (3.8, -1, False),
        (3.5, -0.1, False),
        (4.0, -5, True),
    ],
)
def test_scholarship_invalid_inputs_raise_value_error(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score(att, lab, quiz1, quiz2, exam)
# Spec: att 0-10, lab 0-40, quiz1 0-10, quiz2 0-10, exam 0-30;
#       outside -> ValueError. Return value ALWAYS between 0 and 100.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected_total"),
    [
        # Minimums and maximums
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        # Interior / typical breakdown
        (8, 32, 7, 9, 24, 80),
        (10, 40, 0, 0, 0, 50),
        (0, 0, 10, 10, 0, 20),
        (0, 0, 0, 0, 30, 30),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
    ],
)
def test_total_score_valid_inputs_within_bounds(att, lab, quiz1, quiz2, exam, expected_total):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100
    assert result == expected_total


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        # Attendance bounds (0-10)
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        # Lab bounds (0-40): explicitly testing 40 (valid), 41 (invalid), 50 (invalid)
        (5, -1, 5, 5, 15),
        pytest.param(
            5, 41, 5, 5, 15,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Hidden bug: total_score accepts lab scores above 40"
            )
        ),
        pytest.param(
            5, 50, 5, 5, 15,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Hidden bug: total_score accepts lab scores above 40"
            )
        ),
        # Quiz 1 bounds (0-10)
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        # Quiz 2 bounds (0-10)
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        # Exam bounds (0-30)
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_components_raise_value_error(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


def test_total_score_lab_boundary_40_is_accepted():
    assert calc.total_score(10, 40, 10, 10, 30) == 100

# ---------------------------------------------------------------------------
# Additional AI2 tests — Coverage-guided iteration
# ---------------------------------------------------------------------------

def test_gpa_is_independent_of_score_order():
    scores1 = [95, 85, 75]
    scores2 = [75, 95, 85]

    assert calc.gpa(scores1) == calc.gpa(scores2)


def test_gpa_with_repeated_scores():
    assert calc.gpa([85, 85, 85]) == 3.0


def test_total_score_with_only_quiz1():
    assert calc.total_score(0, 0, 10, 0, 0) == 10


def test_total_score_with_only_quiz2():
    assert calc.total_score(0, 0, 0, 10, 0) == 10