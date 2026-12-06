"""Finds and handles outliers."""

from .cleaning_operation import CleaningOperation


class OutlierHandler(CleaningOperation):
    """Finds and handles outliers in the number columns."""

    def __init__(self):
        """Create an OutlierHandler operation."""
        super().__init__('Outlier Handler')

    def detect_outliers(self, df, method):
        """Return True/False for each number cell. method is 'iqr' or 'zscore'."""
        numbers = df.select_dtypes(include='number')

        if method == 'iqr':
            q1 = numbers.quantile(0.25)
            q3 = numbers.quantile(0.75)
            iqr = q3 - q1
            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr
            return (numbers < lower) | (numbers > upper)
        elif method == 'zscore':
            z = (numbers - numbers.mean()) / numbers.std()
            return z.abs() > 3
        else:
            raise ValueError("method must be 'iqr' or 'zscore'")

    def handle_outliers(self, df, method, action):
        """Remove outliers or replace them. action is 'remove' or 'median'."""
        outliers = self.detect_outliers(df, method)
        df = df.copy()

        if action == 'remove':
            return df[~outliers.any(axis=1)]
        elif action == 'median':
            for col in outliers.columns:
                df[col] = df[col].astype(float)
                df.loc[outliers[col], col] = df[col].median()
            return df
        else:
            raise ValueError("action must be 'remove' or 'median'")

    def process(self, data):
        """Remove outliers using the IQR method."""
        return self.handle_outliers(data, 'iqr', 'remove')
