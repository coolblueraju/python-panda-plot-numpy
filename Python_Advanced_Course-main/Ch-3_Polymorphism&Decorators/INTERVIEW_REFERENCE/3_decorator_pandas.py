"""Pandas decorator reference.
The decorator converts the DataFrame returned by csv_to_parquet and writes it as Parquet.
"""
import pandas as pd


def pandas_decorator(fx):
    def mainfunc(*args):
        response = fx(*args)
        response.to_parquet(r"Ch-3_Polymorphism&Decorators\temp.parquet")
        return response
    return mainfunc


@pandas_decorator
def csv_to_parquet(file_path: str):
    """Reads a CSV file and converts it to a DataFrame.

    Args:
        file_path (str): The path to the CSV file to be read.

    Returns:
        pd.DataFrame: A DataFrame containing the data from the CSV file.
    """
    return pd.read_csv(file_path)


response = csv_to_parquet(r"Ch-3_Polymorphism&Decorators\orders.csv")
print(response.head())

# ================================================================
# INLINE EXPLANATION — Decorator applied to pandas processing
# ================================================================
# The wrapper receives the DataFrame, writes Parquet, and returns the DataFrame.
