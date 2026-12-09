"""
INTERVIEW REFERENCE: OOP WITH PANDAS

KEY IDEA
- DataExt is a wrapper class for data-loading operations.
- file_path is saved as an instance attribute.
- The str type hints document intended types but do not enforce them at runtime.
- pandas read methods return DataFrame objects.
- df.head() shows the first five rows.

RUN FROM PROJECT ROOT
python Ch-1_OOP/INTERVIEW_REFERENCE/4_DataExt_Class.py

EXPECTED RESULT
A pandas table containing data from Ch-1_OOP/Files/orders.json.
The exact DataFrame formatting depends on pandas version.

NOTE
This path is relative to the process working directory. Run from the project root.
"""

import pandas as pd


# ================================================================
# INLINE EXPLANATION — Wrapper class and pandas DataFrames
# ================================================================

class DataExt:

    def __init__(self, file_path: str):
        self.file_path = file_path

    def fetch_text(self, separator: str):
        df = pd.read_csv(self.file_path, sep=separator)
        print(df.head())

    def fetch_json(self):
        df = pd.read_json(self.file_path)
        print(df.head())

    def fetch_parquet(self):
        df = pd.read_parquet(self.file_path)
        print(df.head())


# Source path relative to the project root.
obj = DataExt("Ch-1_OOP/Files/orders.json")
obj.fetch_json()
