
import pandas as pd

from pathlib import Path

data = {
    "employee": [
        "Alice", "Bob", "Charlie",
        "Diana", "Emma", "Frank"
    ],
    "department": [
        "Engineering", "Marketing", "Engineering",
        "HR", "Marketing", "Engineering"
    ],
    "salary": [
        85000, 65000, 95000,
        60000, 75000, 110000
    ],
    "experience": [3, 2, 5, 4, 3, 7]
}

dataframe = pd.DataFrame(data)

output_path = Path.home() / "test_employees.xlsx"

dataframe.to_excel(
    output_path,
    index=False,
    engine="openpyxl"
)

print(f"Excel file created: {output_path}")
