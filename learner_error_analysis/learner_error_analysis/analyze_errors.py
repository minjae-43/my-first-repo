import csv
from collections import Counter

with open("sample_errors.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"전체 문장 수: {len(rows)}")

error_rows = [r for r in rows if r["error_type"] != "없음"]
print(f"오류 문장 수: {len(error_rows)}")

counts = Counter(r["error_type"] for r in error_rows)
print("\n오류 유형별 빈도:")
for error_type, count in counts.most_common():
    print(f"- {error_type}: {count}개")
