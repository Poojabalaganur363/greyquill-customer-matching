
import csv
from itertools import combinations
from score_pair import score_pair, PLAN

# Read customer records
with open("customer-records.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Compare every possible pair
results = []

for a, b in combinations(records, 2):
    result = score_pair(a, b, PLAN)

    results.append({
        "id1": a["record_id"],
        "name1": a["name"],
        "id2": b["record_id"],
        "name2": b["name"],
        "confidence": result.confidence,
        "field_scores": result.field_scores
    })

# Sort from highest similarity to lowest
results.sort(key=lambda x: x["confidence"], reverse=True)

# Display the top 20 pairs
print("\nTOP 20 MOST SIMILAR CUSTOMER PAIRS\n")

for pair in results[:20]:
    print("-----------------------------------")
    print("Record 1:", pair["id1"], "-", pair["name1"])
    print("Record 2:", pair["id2"], "-", pair["name2"])
    print("Confidence:", round(pair["confidence"], 3))
    print("Field scores:", pair["field_scores"])


print("\nDETAILED RECORD COMPARISON\n")

record_ids = ["R0005", "R0096", "R0006", "R0033", "R0008", "R0203"]

for record in records:
    if record["record_id"] in record_ids:
        print("\n", record)


print("\nPOTENTIAL DIFFERENT-PERSON MATCHES\n")

count = 0

for a, b in combinations(records, 2):
    result = score_pair(a, b, PLAN)

    # Look for high name similarity with different phone numbers
    name_score = result.field_scores.get("name", 0)

    phone1 = a["phone"].strip()
    phone2 = b["phone"].strip()

    if name_score >= 0.8 and phone1 and phone2:
        if score_pair(
            a, b, PLAN
        ).field_scores.get("phone", 0) == 0:

            print("-----------------------------------")
            print("Record 1:", a)
            print("Record 2:", b)
            print("Confidence:", round(result.confidence, 3))

            count += 1

            if count == 15:
                break


print("\nVERIFYING SELECTED PAIR\n")

for record in records:
    if record["record_id"] in ["R0002", "R0142"]:
        print(record)
