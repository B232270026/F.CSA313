
import csv
import re
import sys
from collections import defaultdict


EXPECTED_COUNT = 20
REQUIRED_FIELDS = ["name", "email", "age", "country", "role"]

EMAIL_PATTERN = re.compile(
    r"^[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+$"
)


def check_data(filename):
    issues = []
    email_rows = defaultdict(list)

    # CSV файл унших
    try:
        with open(filename, "r", encoding="utf-8-sig",
                  newline="") as file:
            reader = csv.DictReader(file)

            # Толгой мөр шалгах
            if reader.fieldnames != REQUIRED_FIELDS:
                print("Мөр 1: CSV толгой мөр буруу.")
                print(f"Хүлээгдэх: {REQUIRED_FIELDS}")
                print(f"Бодит: {reader.fieldnames}")
                return 1

            rows = list(reader)

    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Файл уншихад алдаа гарлаа: {error}")
        return 1

    print("=" * 50)
    print(f"Шалгаж буй файл: {filename}")
    print(f"Хэрэглэгчийн мөрийн тоо: {len(rows)}")
    print("=" * 50)

    # 1. Мөрийн тоо шалгах
    if len(rows) != EXPECTED_COUNT:
        issues.append(
            f"Мөрийн тоо: {len(rows)} — "
            f"{EXPECTED_COUNT} байх ёстой."
        )

    # Толгой мөр = 1, өгөгдлийн эхний мөр = 2
    for row_number, row in enumerate(rows, start=2):

        # Баганын тоо шалгах
        if None in row or any(
            value is None for value in row.values()
        ):
            issues.append(
                f"Мөр {row_number}: Баганын тоо буруу."
            )

        # 2. Хоосон талбар шалгах
        for field in REQUIRED_FIELDS:
            value = (row.get(field) or "").strip()

            if not value:
                issues.append(
                    f"Мөр {row_number}: "
                    f"{field} талбар хоосон."
                )

        # 3. И-мэйл формат шалгах
        email = (row.get("email") or "").strip()

        if email:
            if not EMAIL_PATTERN.fullmatch(email):
                issues.append(
                    f"Мөр {row_number}: "
                    f"email={email} — формат буруу."
                )

            # Давхардал шалгахад мөрийн дугаар хадгалах
            email_rows[email.lower()].append(row_number)

        # 4. Насны муж шалгах
        age_value = (row.get("age") or "").strip()

        if age_value:
            try:
                age = int(age_value)

                if not 0 < age < 120:
                    issues.append(
                        f"Мөр {row_number}: "
                        f"age={age} — мужаас гадуур."
                    )

            except ValueError:
                issues.append(
                    f"Мөр {row_number}: "
                    f"age={age_value} — бүхэл тоо биш."
                )

    # 5. И-мэйлийн давхардал шалгах
    for email, line_numbers in email_rows.items():
        if len(line_numbers) > 1:
            lines = ", ".join(map(str, line_numbers))

            issues.append(
                f"Мөр {lines}: {email} — давхардсан."
            )

    # Шалгалтын үр дүн
    if issues:
        for issue in issues:
            print(issue)

        print("-" * 50)
        print(f"Нийт илэрсэн асуудал: {len(issues)}")
        print("Үр дүн: FAILED")
        return 1

    print("Мөрийн тоо: PASS")
    print("И-мэйлийн давхардал: PASS")
    print("И-мэйлийн формат: PASS")
    print("Насны муж: PASS")
    print("Хоосон талбар: PASS")
    print("-" * 50)
    print("Нийт илэрсэн асуудал: 0")
    print("Үр дүн: PASSED")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Хэрэглээ: python3 check_data.py <csv_file>")
        sys.exit(1)

    sys.exit(check_data(sys.argv[1]))
