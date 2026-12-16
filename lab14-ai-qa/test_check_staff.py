
import pytest

from check_staff import (
    check_uniqueness,
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


UNITS = {
    "U01": "Компьютерийн ухааны тэнхим"
}


def row(**kw):
    base = {
        "staff_id": "S10001",
        "lastname": "Бат",
        "firstname": "Болд",
        "unit_id": "U01",
        "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш",
        "education": "Магистр",
        "email": "bold.b@example.edu",
        "ext_phone": "1234",
        "room": "304",
        "hire_date": "2015-09-01",
        "updated_at": "2026-03-01",
    }

    base.update(kw)
    return base


def rows_of(*dicts):
    return [
        (n, d)
        for n, d in enumerate(dicts, start=2)
    ]


def codes(found):
    return {
        (n, reason.split()[0])
        for n, reason in found
    }


# ==================================================
# UNIQUENESS
# ==================================================

def test_u1_exact_duplicate_is_found():
    result = check_uniqueness(
        rows_of(row(), row())
    )

    assert (3, "U1") in codes(result)


def test_u1_clean_rows_have_no_duplicates():
    result = check_uniqueness(
        rows_of(
            row(),
            row(
                staff_id="S10002",
                firstname="Сүх",
                email="sukh.b@example.edu",
            ),
        )
    )

    assert result == []


def test_u2_same_id_different_person():
    result = check_uniqueness(
        rows_of(
            row(),
            row(firstname="Дорж"),
        )
    )

    assert (3, "U2") in codes(result)


def test_u2_same_person_not_conflict():
    result = check_uniqueness(
        rows_of(
            row(),
            row(room="305"),
        )
    )

    assert result == []


# ==================================================
# COMPLETENESS
# ==================================================

@pytest.mark.parametrize(
    "field",
    [
        "staff_id",
        "lastname",
        "firstname",
        "unit_id",
        "unit_name",
        "job_title",
        "education",
        "email",
        "hire_date",
        "updated_at",
    ],
)
def test_c1_required_empty(field):
    result = check_completeness(
        rows_of(row(**{field: ""}))
    )

    assert (2, "C1") in codes(result)


@pytest.mark.parametrize(
    "text",
    [
        "-",
        "0",
        "мэдээлэл байхгүй",
        "мэдээлэл байхгvй",
    ],
)
def test_c2_placeholder(text):
    result = check_completeness(
        rows_of(row(education=text))
    )

    assert (2, "C2") in codes(result)


def test_c1_whitespace_only():
    result = check_completeness(
        rows_of(row(email="   "))
    )

    assert (2, "C1") in codes(result)


def test_completeness_clean_row():
    assert check_completeness(
        rows_of(row())
    ) == []


def test_optional_fields_can_be_empty():
    assert check_completeness(
        rows_of(row(ext_phone="", room=""))
    ) == []

@pytest.mark.parametrize("field", ["room", "ext_phone"])
def test_optional_whitespace_is_placeholder(field):
    result = check_completeness(
        rows_of(row(**{field: "   "}))
    )

    assert codes(result) == {(2, "C2")}
# ==================================================
# VALIDITY
# ==================================================

@pytest.mark.parametrize(
    "field, bad_value, expected",
    [
        ("staff_id", "S1234", "V1"),
        ("staff_id", "A12345", "V1"),
        ("email", "bold.example.edu", "V2"),
        ("email", "bold@example", "V2"),
        (
            "email",
            "a@example.edu;b@example.edu",
            "V3",
        ),
        ("ext_phone", "123", "V4"),
        ("ext_phone", "12345", "V4"),
        ("ext_phone", "12ab", "V4"),
        ("room", "32", "V5"),
        ("room", "321a", "V5"),
        ("room", "321А", "V5"),
        ("hire_date", "2015/09/01", "V6"),
        ("hire_date", "2025-02-30", "V6"),
        ("hire_date", "2026-09-02", "V7"),
        ("updated_at", "2026/03/01", "V8"),
        ("updated_at", "2026-02-30", "V8"),
    ],
)
def test_validity_invalid_values(
    field, bad_value, expected
):
    result = check_validity(
        rows_of(row(**{field: bad_value}))
    )

    assert (2, expected) in codes(result)


@pytest.mark.parametrize(
    "field, good_value",
    [
        ("staff_id", "S00001"),
        ("email", "a@example.edu"),
        ("ext_phone", "0123"),
        ("room", "304"),
        ("room", "321а"),
        ("hire_date", "2026-09-01"),
        ("updated_at", "2024-09-01"),
    ],
)
def test_validity_valid_values(field, good_value):
    assert check_validity(
        rows_of(row(**{field: good_value}))
    ) == []


def test_validity_skips_missing_values():
    assert check_validity(
        rows_of(
            row(
                email="",
                ext_phone="-",
                room="0",
                updated_at="",
            )
        )
    ) == []


# ==================================================
# CONSISTENCY
# ==================================================

@pytest.mark.parametrize(
    "field, bad_value, expected",
    [
        ("lastname", "Бoлд", "S1"),
        ("firstname", "Сvх", "S1"),
        ("lastname", "Бат1", "S1"),
        ("lastname", " Бат", "S2"),
        ("firstname", "Болд ", "S2"),
        ("firstname", "Бо лд", "S2"),
        ("job_title", "багш", "S3"),
        ("education", "магистр", "S4"),
        ("education", "PhD", "S4"),
    ],
)
def test_consistency_invalid_values(
    field, bad_value, expected
):
    result = check_consistency(
        rows_of(row(**{field: bad_value}))
    )

    assert (2, expected) in codes(result)


def test_consistency_clean_row():
    assert check_consistency(
        rows_of(row())
    ) == []


def test_consistency_hyphen_allowed():
    assert check_consistency(
        rows_of(row(firstname="Бат-Эрдэнэ"))
    ) == []


def test_consistency_skips_missing_values():
    assert check_consistency(
        rows_of(
            row(
                lastname="",
                firstname="-",
                education="0",
            )
        )
    ) == []


# ==================================================
# ACCURACY
# ==================================================

def test_a1_unknown_unit_id():
    result = check_accuracy(
        rows_of(row(unit_id="U99")),
        UNITS,
    )

    assert codes(result) == {(2, "A1")}


def test_a2_wrong_unit_name():
    result = check_accuracy(
        rows_of(row(unit_name="Буруу нэр")),
        UNITS,
    )

    assert codes(result) == {(2, "A2")}


def test_accuracy_clean_row():
    assert check_accuracy(
        rows_of(row()),
        UNITS,
    ) == []


def test_accuracy_missing_id_not_counted():
    assert check_accuracy(
        rows_of(row(unit_id="")),
        UNITS,
    ) == []


# ==================================================
# TIMELINESS
# ==================================================

def test_t1_stale_date():
    result = check_timeliness(
        rows_of(row(updated_at="2024-08-31"))
    )

    assert codes(result) == {(2, "T1")}


@pytest.mark.parametrize(
    "updated_at",
    [
        "2024-09-01",
        "2024-09-02",
        "2026-09-01",
    ],
)
def test_t1_boundary_and_recent_dates(updated_at):
    assert check_timeliness(
        rows_of(row(updated_at=updated_at))
    ) == []


def test_timeliness_skips_invalid_date():
    assert check_timeliness(
        rows_of(row(updated_at="invalid"))
    ) == []


def test_timeliness_skips_missing_date():
    assert check_timeliness(
        rows_of(row(updated_at=""))
    ) == []


# ==================================================
# K-ANONYMITY
# ==================================================

def test_k_anonymity_single_row():
    assert k_anonymity(
        rows_of(row())
    ) == [2]


def test_k_anonymity_shared_combination():
    result = k_anonymity(
        rows_of(
            row(),
            row(staff_id="S10002"),
        )
    )

    assert result == []


def test_k_anonymity_mixed_combinations():
    result = k_anonymity(
        rows_of(
            row(),
            row(staff_id="S10002"),
            row(
                staff_id="S10003",
                education="Доктор",
            ),
        )
    )

    assert result == [4]
