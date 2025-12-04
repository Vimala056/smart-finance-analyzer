import pandas as pd

class DataCleaner:
    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Basic cleaning for expense data.
        Removes null values, fixes amount column, strips text, and ensures correct formats.
        """

        # Remove rows where amount is missing or invalid
        df = df.dropna(subset=["amount"])
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
        df = df.dropna(subset=["amount"])

        # Clean text columns
        df["description"] = df["description"].astype(str).str.strip().str.lower()
        df["category"] = df["category"].astype(str).str.strip().str.lower()

        # Convert date to proper format
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.dropna(subset=["date"])

        return df