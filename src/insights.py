import pandas as pd

class Insights:
    def __init__(self, df):
        self.df = df.copy()

    def total_spending(self):
        return float(self.df["amount"].sum())

    def category_wise_spending(self):
        return self.df.groupby("category")["amount"].sum().sort_values(ascending=False)

    def monthly_spending(self):
        df = self.df.copy()
        df["month"] = df["date"].dt.to_period("M")
        return df.groupby("month")["amount"].sum()

    def highest_spending_category(self):
        cat_sum = self.category_wise_spending()
        return cat_sum.idxmax(), float(cat_sum.max())

    def generate_financial_health_score(self):
        """
        Creates a simple score based on:
        - Number of categories
        - Spending spread
        - Monthly variations
        """
        try:
            total = self.total_spending()
            cat_variety = len(self.df["category"].unique())
            monthly_var = self.monthly_spending().std()

            score = 70
            score += min(cat_variety * 2, 20)

            if monthly_var < 1000:
                score += 10

            return round(min(score, 100), 2)

        except:
            return 50