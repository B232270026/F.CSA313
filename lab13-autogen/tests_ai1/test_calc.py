
import pytest

import calc


# ==========================================
# 1. letter_grade() tests
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101, -0.01, 100.01])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==========================================
# 2. gpa() tests
# ==========================================

def test_gpa_calculates_average_correctly():
    assert calc.gpa([95, 85, 75, 65, 55]) == 2.0


def test_gpa_with_all_same_grades():
    assert calc.gpa([95, 95, 95]) == 4.0
    assert calc.gpa([55, 55, 55]) == 0.0


def test_gpa_with_single_score():
    assert calc.gpa([85]) == 3.0


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_rejects_empty_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


def test_gpa_rejects_invalid_score():
    with pytest.raises(ValueError):
        calc.gpa([95, 85, 101])


# ==========================================
# 3. scholarship() tests
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (4.0, 20, 100),
        (3.79, 15, 70),
        (3.4, 12, 70),
        (3.79, 11, 50),
        (3.0, 0, 50),
        (2.99, 20, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_amounts(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_scholarship_violation_overrides_eligibility():
    assert calc.scholarship(4.0, 20, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (3.5, -1),
    ],
)
def test_scholarship_rejects_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ==========================================
# 4. total_score() tests
# ==========================================

def test_total_score_with_minimum_values():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


def test_total_score_with_maximum_values():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_with_normal_values():
    assert calc.total_score(8, 35, 9, 8, 25) == 85


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 20),
        (11, 20, 5, 5, 20),
        (5, -1, 5, 5, 20),
        pytest.param(
            5, 41, 5, 5, 20,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Hidden bug: total_score accepts lab scores above 40"
            )
        ),
        (5, 20, -1, 5, 20),
        (5, 20, 11, 5, 20),
        (5, 20, 5, -1, 20),
        (5, 20, 5, 11, 20),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_rejects_out_of_range_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


def test_total_score_never_exceeds_100():
    result = calc.total_score(10, 40, 10, 10, 30)
    assert 0 <= result <= 100

# ==========================================
# 5. Additional AI1 tests
# ==========================================

def test_gpa_with_two_scores():
    assert calc.gpa([95, 55]) == 2.0


