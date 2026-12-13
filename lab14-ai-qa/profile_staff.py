
import csv
from collections import Counter


with open("staff.csv", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

print(f"Нийт өгөгдлийн мөр: {len(rows)}")
print(f"Нийт багана: {len(fields)}")

for field in fields:
    values = [r[field] or "" for r in rows]
    counts = Counter(values)

    empty = sum(not v.strip() for v in values)

    print("\n" + "=" * 60)
    print(f"Багана: {field}")
    print(f"Өвөрмөц утга: {len(counts)}")
    print(f"Хоосон утга: {empty}")
    print("Утгын давтамж:")

    for value, count in counts.most_common():
        print(f"  {value!r}: {count}")

