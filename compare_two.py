
import csv
import sys

from score_pair import score_pair, PLAN

if len(sys.argv) != 3:
    print("Usage: python compare_two.py RECORD_ID_1 RECORD_ID_2")
    sys.exit(1)

id1 = sys.argv[1]
id2 = sys.argv[2]

with open("customer-records.csv", "r", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

record1 = next(
    (r for r in records if r["record_id"] == id1), None
)

record2 = next(
    (r for r in records if r["record_id"] == id2), None
)

if record1 is None or record2 is None:
    print("One or both record IDs were not found.")
    sys.exit(1)

result = score_pair(record1, record2, PLAN)

print("\nCUSTOMER RECORD COMPARISON")
print("--------------------------")
print("Record 1:", id1, "-", record1["name"])
print("Record 2:", id2, "-", record2["name"])
print("Confidence:", round(result.confidence, 3))
print("Algorithm:", result.algorithm)
print("Field scores:", result.field_scores)
