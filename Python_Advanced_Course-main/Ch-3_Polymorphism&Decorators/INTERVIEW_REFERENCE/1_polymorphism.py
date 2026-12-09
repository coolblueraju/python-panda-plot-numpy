"""Polymorphism/duck typing reference.
All objects have fetch(), so each obj.fetch() call dispatches to the object's class.
Expected output: Fetching data from Database...
"""

# ================================================================
# INLINE EXPLANATION — Polymorphism and duck typing
# ================================================================
# Python selects the fetch() implementation from the object's actual class.

class api_fetch:
    def fetch(self):
        print("Fetching data from API...")


class database_fetch:
    def fetch(self):
        print("Fetching data from Database...")


class s3_fetch:
    def fetch(self):
        print("Fetching data from S3...")


obj = database_fetch()
obj.fetch()
