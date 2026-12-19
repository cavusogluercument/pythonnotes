"""JSON and CSV serialization."""
import csv
import io
import json

if __name__ == "__main__":
    records = [{"name": "Ada", "score": 90}]
    print(json.dumps(records, indent=2))
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(records)
    print(output.getvalue())
