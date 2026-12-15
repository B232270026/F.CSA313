
import pytest
from hypothesis import given, settings, strategies as st, example

import calc


# Property 1: GPA үргэлж 0-4 хооронд байна
@given(
    scores=st.lists(
        st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False),
        min_size=1,
        max_size=20,
    )
)
def test_gpa_is_within_valid_range(scores):
    result = calc.gpa(scores)
    assert 0 <= result <= 4


# Property 2: Дүнгийн дараалал солигдоход GPA өөрчлөгдөхгүй
@given(
    scores=st.lists(
        st.integers(min_value=0, max_value=100),
        min_size=1,
        max_size=20,
    )
)
def test_gpa_is_order_independent(scores):
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


# Property 3: Ижил дүнг давтахад GPA тухайн дүнгийн оноотой тэнцүү
@given(score=st.integers(min_value=0, max_value=100))
def test_repeated_scores_have_same_gpa(score):
    expected = calc._POINTS[calc.letter_grade(score)]
    assert calc.gpa([score] * 5) == expected


# Property 4: Зөрчилтэй бол тэтгэлэг үргэлж 0 байна
@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=100),
)
def test_violation_means_no_scholarship(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


# Property 5: Тэтгэлгийн хэмжээ зөвшөөрөгдсөн утгуудын нэг байна
@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=100),
    violation=st.booleans(),
)
def test_scholarship_has_valid_amount(gpa_val, credits, violation):
    result = calc.scholarship(gpa_val, credits, violation)
    assert result in (0, 50, 70, 100)


# Property 6: Хүчинтэй онооны нийлбэр 0-100 хооронд байна
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_is_within_0_100(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


# Property 7: Лабын оноо 40-өөс их бол ValueError үүсэх ёстой
@pytest.mark.xfail(
    strict=True,
    reason="Hidden bug: total_score accepts lab scores above 40"
)
@example(lab=41)
@given(lab=st.integers(min_value=41, max_value=50))
def test_lab_score_above_40_is_rejected(lab):
    with pytest.raises(ValueError):
        calc.total_score(10, lab, 10, 10, 30)

# Property 8: Ирцийн оноо доод хязгаараас бага бол алдаа үүснэ
@given(att=st.integers(min_value=-10, max_value=-1))
def test_attendance_below_minimum_is_rejected(att):
    with pytest.raises(ValueError):
        calc.total_score(att, 20, 5, 5, 20)


# Property 9: Ирцийн оноо дээд хязгаараас их бол алдаа үүснэ
@given(att=st.integers(min_value=11, max_value=20))
def test_attendance_above_maximum_is_rejected(att):
    with pytest.raises(ValueError):
        calc.total_score(att, 20, 5, 5, 20)


# Property 10: Лабын оноо доод хязгаараас бага бол алдаа үүснэ
@given(lab=st.integers(min_value=-10, max_value=-1))
def test_lab_below_minimum_is_rejected(lab):
    with pytest.raises(ValueError):
        calc.total_score(5, lab, 5, 5, 20)


# Property 11: Quiz 1 доод хязгаараас бага бол алдаа үүснэ
@given(quiz1=st.integers(min_value=-10, max_value=-1))
def test_quiz1_below_minimum_is_rejected(quiz1):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, quiz1, 5, 20)


# Property 12: Quiz 1 дээд хязгаараас их бол алдаа үүснэ
@given(quiz1=st.integers(min_value=11, max_value=20))
def test_quiz1_above_maximum_is_rejected(quiz1):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, quiz1, 5, 20)


# Property 13: Quiz 2 доод хязгаараас бага бол алдаа үүснэ
@given(quiz2=st.integers(min_value=-10, max_value=-1))
def test_quiz2_below_minimum_is_rejected(quiz2):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, quiz2, 20)


# Property 14: Quiz 2 дээд хязгаараас их бол алдаа үүснэ
@given(quiz2=st.integers(min_value=11, max_value=20))
def test_quiz2_above_maximum_is_rejected(quiz2):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, quiz2, 20)


# Property 15: Шалгалтын оноо доод хязгаараас бага бол алдаа үүснэ
@given(exam=st.integers(min_value=-10, max_value=-1))
def test_exam_below_minimum_is_rejected(exam):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, 5, exam)


# Property 16: Шалгалтын оноо дээд хязгаараас их бол алдаа үүснэ
@given(exam=st.integers(min_value=31, max_value=40))
def test_exam_above_maximum_is_rejected(exam):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, 5, exam)