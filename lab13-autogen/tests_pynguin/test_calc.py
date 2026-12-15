#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Z\x18b\xc6:\x82X'\xbd\xf2eY\xbd")


def test_1():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1828.01)


def test_2():
    var_0 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_0 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"$\xcf\xab")


def test_4():
    var_0 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_0 == 0
    var_91 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_91 == 0


def test_5():
    var_81 = calc_.scholarship(gpa_val=3, credits=100, has_violation={})
    assert var_81 == 50
    with pytest.raises(ValueError):
        calc_.gpa(scores=())


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=1466.1,
            credits=set(),
            has_violation=b"\xfdf\x06\xec\xd8-\x1b\xcf\x15\xa85\x93n\x81,6",
        )


def test_7():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1, credits={}, has_violation=[])


def test_8():
    var_0 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=179, lab=var_0, quiz1=None, quiz2=var_0, exam={10, -321.35, 3}
        )


def test_9():
    var_0 = 9.148267132218672
    var_139 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_139 == pytest.approx(45.74133566109336, abs=0.01, rel=0.01)
    var_140 = calc_.scholarship(gpa_val=False, credits=var_139, has_violation=var_0)
    assert var_140 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1545, lab=var_0, quiz1=str, quiz2=[880, var_139, var_140], exam=-878.21
        )


def test_10():
    var_0 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_0 == 0
    var_77 = calc_.gpa(scores=[False])
    assert var_77 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_11():
    var_0 = 9.148267132218672
    var_139 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_139 == pytest.approx(45.74133566109336, abs=0.01, rel=0.01)
    var_140 = calc_.scholarship(gpa_val=False, credits=var_139, has_violation=var_0)
    assert var_140 == 0


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-664.25, has_violation=704.27)


def test_13():
    var_81 = calc_.scholarship(gpa_val=3.8, credits=2369.35, has_violation=[])
    assert var_81 == 100
    var_104 = hash
    with pytest.raises(ValueError):
        calc_.total_score(att=3, lab=-558.24, quiz1=var_104, quiz2=var_81, exam=var_104)


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"X|")


def test_15():
    var_81 = calc_.scholarship(gpa_val=3, credits=100, has_violation={})
    assert var_81 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=var_81, quiz1=var_81, quiz2=-1249.03, exam=var_81
        )


def test_16():
    var_81 = calc_.scholarship(gpa_val=3.8, credits=2369.35, has_violation=[])
    assert var_81 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_81, quiz1=var_81, quiz2=var_81, exam=var_81
        )


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'"8G>\x95|\xdc\xa0\xcd>)\x00>\xaa\xfbn')


def test_18():
    var_81 = calc_.scholarship(gpa_val=3, credits=100, has_violation={})
    assert var_81 == 50


def test_19():
    var_81 = 3.0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=var_81, quiz1=var_81, quiz2=-1249.03, exam=var_81
        )


def test_20():
    var_0 = 7.529599275272599
    var_111 = calc_.letter_grade(score=var_0)
    assert var_111 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-181)


def test_21():
    var_81 = calc_.scholarship(gpa_val=3.8, credits=2369.35, has_violation=[])
    assert var_81 == 100


def test_22():
    var_81 = calc_.scholarship(gpa_val=3.4, credits=False, has_violation={})
    assert var_81 == 50


def test_23():
    var_0 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=-2230.99,
            quiz2=None,
            exam=lambda *args, **kwargs: "xeG\nvU6{1cUk!?",
        )


def test_24():
    var_0 = 9.89764214069363
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=242)


def test_25():
    var_0 = 3.8
    var_147 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=None)
    assert var_147 == 50


def test_26():
    var_0 = 9.89764214069363
    var_155 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_155 == pytest.approx(49.488210703468155, abs=0.01, rel=0.01)
    var_156 = str
    var_157 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=())
    assert var_157 == 0
    var_158 = calc_.letter_grade(score=True)
    assert var_158 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_155, quiz1=var_157, quiz2=840, exam=var_156
        )
