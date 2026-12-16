
#!/usr/bin/env python3

import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import date


AS_OF = date(2026, 9, 1)
STALE_BEFORE = date(2024, 9, 1)

REQUIRED_FIELDS = (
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
)

OPTIONAL_FIELDS = ("ext_phone", "room")

JOB_TITLES = {
    "Профессор",
    "Дэд профессор",
    "Ахлах багш",
    "Багш",
    "Туслах багш",
    "Мэргэжилтэн",
    "Ахлах мэргэжилтэн",
    "Нягтлан бодогч",
    "Номын санч",
    "Инженер",
    "Менежер",
}

EDUCATIONS = {
    "Бакалавр",
    "Магистр",
    "Доктор",
}

PLACEHOLDERS = {
    "-",
    "0",
    "мэдээлэл байхгүй",
}

EMAIL_RE = re.compile(
    r"[^@\s,;]+@[^@\s,;.]+"
    r"(?:\.[^@\s,;.]+)+"
)


def load(path):
    """Толгой мөр = 1, эхний өгөгдлийн мөр = 2."""
    with open(path, encoding="utf-8", newline="") as f:
        return [
            (n, r)
            for n, r in enumerate(
                csv.DictReader(f), start=2
            )
        ]


def value(row, field):
    return row.get(field) or ""


def normalize_placeholder(text):
    """Орлуулагч утгын төстэй тэмдэгтүүдийг таних."""
    mapping = str.maketrans({
        "a": "а",
        "e": "е",
        "o": "о",
        "p": "р",
        "c": "с",
        "x": "х",
        "y": "у",
        "v": "ү",
        "h": "н",
        "k": "к",
        "b": "в",
        "m": "м",
        "t": "т",
    })

    return " ".join(
        text.strip().lower().translate(mapping).split()
    )


def is_placeholder(text):
    return normalize_placeholder(text) in PLACEHOLDERS


def is_missing(text):
    return not text.strip() or is_placeholder(text)


def parse_date(text):
    if not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text
    ):
        return None

    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def is_cyrillic_letter(char):
    return (
        char.isalpha()
        and "\u0400" <= char <= "\u052f"
    )


# ==================================================
# 1. UNIQUENESS
# ==================================================

def check_uniqueness(rows):
    found = []
    seen = set()
    seen_ids = {}

    for n, r in rows:

        # U1: бүх талбараараа ижил мөр
        key = tuple(r.values())

        if key in seen:
            found.append((n, "U1 яг ижил мөр"))

        seen.add(key)

        # U2: ижил ID өөр хүнд олгогдсон
        staff_id = value(r, "staff_id")
        lastname = value(r, "lastname")
        firstname = value(r, "firstname")

        if any(is_missing(x) for x in (
            staff_id, lastname, firstname
        )):
            continue

        person = (lastname, firstname)

        if staff_id in seen_ids:
            if seen_ids[staff_id] != person:
                found.append(
                    (n, "U2 staff_id өөр хүнд олгогдсон")
                )
        else:
            seen_ids[staff_id] = person

    return found


# ==================================================
# 2. COMPLETENESS
# ==================================================

def check_completeness(rows):
    found = []

    for n, r in rows:
        for field in REQUIRED_FIELDS:
            text = value(r, field)

            if not text.strip():
                found.append(
                    (n, f"C1 {field} хоосон")
                )

            elif is_placeholder(text):
                found.append(
                    (n, f"C2 {field} орлуулагч утга")
                )

        # Заавал бус талбар хоосон байж болно.
        # Харин орлуулагч утгыг тусад нь илрүүлнэ.
        for field in OPTIONAL_FIELDS:
            text = value(r, field)

            if is_placeholder(text) or (
                text != "" and not text.strip()
            ):
                found.append(
                    (n, f"C2 {field} орлуулагч утга")
                )

    return found


# ==================================================
# 3. VALIDITY
# ==================================================

def check_validity(rows):
    found = []

    for n, r in rows:

        staff_id = value(r, "staff_id")

        if not is_missing(staff_id):
            if not re.fullmatch(r"S[0-9]{5}", staff_id):
                found.append(
                    (n, "V1 staff_id формат буруу")
                )

        email = value(r, "email")

        if not is_missing(email):

            if email.count("@") > 1:
                found.append(
                    (n, "V3 олон email эсвэл олон @")
                )

            elif not EMAIL_RE.fullmatch(email):
                found.append(
                    (n, "V2 email формат буруу")
                )

        phone = value(r, "ext_phone")

        if not is_missing(phone):
            if not re.fullmatch(r"[0-9]{4}", phone):
                found.append(
                    (n, "V4 ext_phone формат буруу")
                )

        room = value(r, "room")

        if not is_missing(room):
            valid_room = bool(
                re.fullmatch(r"[0-9]{3}", room)
            )

            if len(room) == 4:
                valid_room = (
                    bool(re.fullmatch(
                        r"[0-9]{3}", room[:3]
                    ))
                    and is_cyrillic_letter(room[3])
                    and room[3].islower()
                )

            if not valid_room:
                found.append(
                    (n, "V5 room формат буруу")
                )

        hire_date = value(r, "hire_date")

        if not is_missing(hire_date):
            parsed = parse_date(hire_date)

            if parsed is None:
                found.append(
                    (n, "V6 hire_date формат буруу")
                )

            elif parsed > AS_OF:
                found.append(
                    (n, "V7 hire_date ирээдүйн огноо")
                )

        updated_at = value(r, "updated_at")

        if not is_missing(updated_at):
            if parse_date(updated_at) is None:
                found.append(
                    (n, "V8 updated_at формат буруу")
                )

    return found


# ==================================================
# 4. CONSISTENCY
# ==================================================

def check_consistency(rows):
    found = []

    for n, r in rows:

        for field in ("lastname", "firstname"):
            text = value(r, field)

            if is_missing(text):
                continue

            if any(ch.isspace() for ch in text):
                found.append(
                    (n, f"S2 {field} илүү зай")
                )

            if any(
                not is_cyrillic_letter(ch)
                and ch != "-"
                and not ch.isspace()
                for ch in text
            ):
                found.append(
                    (n, f"S1 {field} бичиг үсэг буруу")
                )

        job = value(r, "job_title")

        if not is_missing(job):
            if job not in JOB_TITLES:
                found.append(
                    (n, "S3 job_title жагсаалтаас гадуур")
                )

        education = value(r, "education")

        if not is_missing(education):
            if education not in EDUCATIONS:
                found.append(
                    (n, "S4 education жагсаалтаас гадуур")
                )

    return found


# ==================================================
# 5. ACCURACY
# ==================================================

def check_accuracy(rows, units):
    found = []

    for n, r in rows:
        unit_id = value(r, "unit_id")
        unit_name = value(r, "unit_name")

        if is_missing(unit_id):
            continue

        if unit_id not in units:
            found.append(
                (n, "A1 unit_id лавлахад байхгүй")
            )
            continue

        if not is_missing(unit_name):
            if unit_name != units[unit_id]:
                found.append(
                    (n, "A2 unit_name лавлахтай зөрсөн")
                )

    return found


# ==================================================
# 6. TIMELINESS
# ==================================================

def check_timeliness(rows):
    found = []

    for n, r in rows:
        updated_at = value(r, "updated_at")

        if is_missing(updated_at):
            continue

        parsed = parse_date(updated_at)

        # Форматын алдааг Validity хэмжүүрт тоолно.
        if parsed is None:
            continue

        if parsed < STALE_BEFORE:
            found.append(
                (n, "T1 updated_at хуучирсан")
            )

    return found


# ==================================================
# K-ANONYMITY
# ==================================================

def k_anonymity(
    rows,
    qi=("unit_id", "job_title", "education")
):
    keys = [
        tuple(value(r, field) for field in qi)
        for _, r in rows
    ]

    counts = Counter(keys)

    return [
        n
        for (n, _), key in zip(rows, keys)
        if counts[key] == 1
    ]


# ==================================================
# ҮР ДҮН
# ==================================================

DIMENSIONS = [
    ("Uniqueness", check_uniqueness),
    ("Completeness", check_completeness),
    ("Validity", check_validity),
    ("Consistency", check_consistency),
    ("Accuracy", check_accuracy),
    ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)

    units = {
        r["unit_id"]: r["unit_name"]
        for _, r in load(units_path)
    }

    total = len(rows)
    summary = {}
    rule_rows = defaultdict(set)

    for dim, fn in DIMENSIONS:

        if dim == "Accuracy":
            found = fn(rows, units)
        else:
            found = fn(rows)

        print(f"\n== {dim} ==")

        for n, why in found:
            print(f"  Мөр {n}: {why}")

            code = why.split()[0]
            rule_rows[code].add(n)

        # Нэг хэмжүүрт нэг мөрийг нэг удаа тоолно.
        summary[dim] = len({
            n for n, _ in found
        })

    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(
        f"{'Хэмжүүр':<14}"
        f"{'Зөрчилтэй мөр':>15}"
        f"{'Оноо':>9}"
    )

    for dim, _ in DIMENSIONS:
        bad = summary[dim]

        score = (
            100 * (total - bad) / total
            if total else 0
        )

        print(
            f"{dim:<14}"
            f"{bad:>15}"
            f"{score:>8.1f}%"
        )

    print("\nДҮРЭМ БҮРИЙН ҮР ДҮН")

    all_codes = [
        "U1", "U2",
        "C1", "C2",
        "V1", "V2", "V3", "V4",
        "V5", "V6", "V7", "V8",
        "S1", "S2", "S3", "S4",
        "A1", "A2", "T1",
    ]

    for code in all_codes:
        numbers = sorted(rule_rows[code])
        print(
            f"{code}: {len(numbers)} мөр — {numbers}"
        )

    unique_rows = k_anonymity(rows)

    print(
        "\nk-anonymity "
        "(unit_id, job_title, education)"
    )

    print(f"k=1 мөрийн тоо: {len(unique_rows)}")
    print(f"k=1 мөрийн дугаарууд: {unique_rows}")

    return summary


if __name__ == "__main__":

    if len(sys.argv) != 3:
        sys.exit(
            "Хэрэглээ: python3 check_staff.py "
            "staff.csv units.csv"
        )

    run(sys.argv[1], sys.argv[2])
