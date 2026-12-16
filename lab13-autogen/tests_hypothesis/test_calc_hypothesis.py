
import pytest
from hypothesis import given, strategies as st, example

import calc


ATT = st.integers(0, 10)
LAB = st.integers(0, 40)
QUIZ = st.integers(0, 10)
EXAM = st.integers(0, 30)

POINTS = {
    "A": 4,
    "B": 3,
    "C": 2,
    "D": 1,
    "F": 0,
}


# Property 1: Мужийн инвариант
@given(
    scores=st.lists(
        st.floats(
            min_value=0,
            max_value=100,
            allow_nan=False,
            allow_infinity=False,
        ),
        min_size=1,
        max_size=20,
    )
)
def test_gpa_is_within_valid_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# Property 2: Метаморф шинж
@given(
    scores=st.lists(
        st.integers(0, 100),
        min_size=1,
        max_size=20,
    )
)
def test_gpa_is_order_independent(scores):
    assert calc.gpa(scores) == calc.gpa(
        list(reversed(scores))
    )


# Property 3: Ижил дүнгийн GPA
@given(score=st.integers(0, 100))
def test_repeated_scores_have_same_gpa(score):
    expected = POINTS[calc.letter_grade(score)]
    assert calc.gpa([score] * 5) == expected


# Property 4: Зөрчилтэй бол тэтгэлэггүй
@given(
    gpa_val=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False,
    ),
    credits=st.integers(0, 100),
)
def test_violation_means_no_scholarship(
    gpa_val, credits
):
    assert calc.scholarship(
        gpa_val, credits, True
    ) == 0


# Property 5: Гаралтын олонлог
@given(
    gpa_val=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False,
    ),
    credits=st.integers(0, 100),
    violation=st.booleans(),
)
def test_scholarship_has_valid_amount(
    gpa_val, credits, violation
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) in (0, 50, 70, 100)


# Property 6: Нийт онооны инвариант
@given(
    att=ATT,
    lab=LAB,
    quiz1=QUIZ,
    quiz2=QUIZ,
    exam=EXAM,
)
def test_total_score_is_within_0_100(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(
        att, lab, quiz1, quiz2, exam
    )
    assert 0 <= result <= 100


# Property 7: Лабын дээд хязгаарын алдааны гэрээ
@pytest.mark.xfail(
    strict=True,
    reason="Hidden bug: total_score accepts lab scores above 40",
)
@example(
    att=10,
    lab=41,
    quiz1=10,
    quiz2=10,
    exam=30,
)
@given(
    att=ATT,
    lab=st.integers(41, 100),
    quiz1=QUIZ,
    quiz2=QUIZ,
    exam=EXAM,
)
def test_lab_score_above_40_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 8: Ирцийн доод хязгаар
@given(
    att=st.integers(-100, -1),
    lab=LAB,
    quiz1=QUIZ,
    quiz2=QUIZ,
    exam=EXAM,
)
def test_attendance_below_minimum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 9: Ирцийн дээд хязгаар
@given(
    att=st.integers(11, 100),
    lab=LAB,
    quiz1=QUIZ,
    quiz2=QUIZ,
    exam=EXAM,
)
def test_attendance_above_maximum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 10: Лабын доод хязгаар
@given(
    att=ATT,
    lab=st.integers(-100, -1),
    quiz1=QUIZ,
    quiz2=QUIZ,
    exam=EXAM,
)
def test_lab_below_minimum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 11: Quiz 1-ийн доод хязгаар
@given(
    att=ATT,
    lab=LAB,
    quiz1=st.integers(-100, -1),
    quiz2=QUIZ,
    exam=EXAM,
)
def test_quiz1_below_minimum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 12: Quiz 1-ийн дээд хязгаар
@given(
    att=ATT,
    lab=LAB,
    quiz1=st.integers(11, 100),
    quiz2=QUIZ,
    exam=EXAM,
)
def test_quiz1_above_maximum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 13: Quiz 2-ын доод хязгаар
@given(
    att=ATT,
    lab=LAB,
    quiz1=QUIZ,
    quiz2=st.integers(-100, -1),
    exam=EXAM,
)
def test_quiz2_below_minimum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 14: Quiz 2-ын дээд хязгаар
@given(
    att=ATT,
    lab=LAB,
    quiz1=QUIZ,
    quiz2=st.integers(11, 100),
    exam=EXAM,
)
def test_quiz2_above_maximum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 15: Шалгалтын доод хязгаар
@given(
    att=ATT,
    lab=LAB,
    quiz1=QUIZ,
    quiz2=QUIZ,
    exam=st.integers(-100, -1),
)
def test_exam_below_minimum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 16: Шалгалтын дээд хязгаар
@given(
    att=ATT,
    lab=LAB,
    quiz1=QUIZ,
    quiz2=QUIZ,
    exam=st.integers(31, 100),
)
def test_exam_above_maximum_is_rejected(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Property 17: Монотон шинж
@given(
    first=st.integers(0, 100),
    second=st.integers(0, 100),
)
def test_letter_grade_is_monotonic(first, second):
    low, high = sorted([first, second])

    assert POINTS[calc.letter_grade(low)] <= \
        POINTS[calc.letter_grade(high)]
