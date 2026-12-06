"""Data cleaning classes for the library."""

import pandas as pd
from abc import ABC, abstractmethod


class CleaningOperation(ABC):
    """Abstract parent class for all cleaning operations."""

    def __init__(self, name):
        """Create an operation with a name."""
        self._name = name

    @property
    def name(self):
        """Return the name of the operation."""
        return self._name

    @abstractmethod
    def process(self, data):
        """Clean the data. Each child class must override this method."""
        pass

    def __repr__(self):
        """Return a readable text of the operation."""
        return f'{type(self).__name__}({self._name})'

    def __eq__(self, other):
        """Two operations are equal if they have the same name."""
        return isinstance(other, CleaningOperation) and self._name == other._name


class MissingValue(CleaningOperation):
    """Handles missing values in a DataFrame."""

    def __init__(self):
        """Create a MissingValue operation."""
        super().__init__('Missing Value')

    def detect_missing_values(self, data):
        """Return the number of missing values in each column."""
        return data.isnull().sum()

    def process(self, data):
        """Drop the rows that have missing values."""
        return data.dropna()


class Duplicate(CleaningOperation):
    """Handles duplicate rows in a DataFrame."""

    def __init__(self):
        """Create a Duplicate operation."""
        super().__init__('Duplicate')

    def detect_duplicates(self, data):
        """Return the number of duplicate rows."""
        return data.duplicated().sum()

    def remove_duplicates(self, data):
        """Return the data without duplicate rows."""
        return data.drop_duplicates()

    def process(self, data):
        """Remove the duplicate rows."""
        return self.remove_duplicates(data)


class CleanText(CleaningOperation):
    """Cleans the text columns in a DataFrame."""

    def __init__(self):
        """Create a CleanText operation."""
        super().__init__('Clean Text')

    def remove_extra_spaces(self, data):
        """Remove extra spaces from all text columns."""
        data = data.copy()
        for col in data.columns:
            if data[col].dtype == 'object':
                data[col] = data[col].str.strip().str.replace(r'\s+', ' ', regex=True)
        return data

    def process(self, data):
        """Remove extra spaces from the text columns."""
        return self.remove_extra_spaces(data)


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
                df.loc[outliers[col], col] = df[col].median()
            return df
        else:
            raise ValueError("action must be 'remove' or 'median'")

    def process(self, data):
        """Remove outliers using the IQR method."""
        return self.handle_outliers(data, 'iqr', 'remove')


class DataCleaner:
    """Holds a list of cleaning operations and runs them on a dataset."""

    def __init__(self):
        """Create a cleaner with no operations."""
        self._operations = []

    @property
    def operations(self):
        """Return the operations as a tuple."""
        return tuple(self._operations)

    def add_operation(self, operation):
        """Add a CleaningOperation to the cleaner."""
        if not isinstance(operation, CleaningOperation):
            raise TypeError('operation must be a CleaningOperation')
        self._operations.append(operation)

    def clean_dataset(self, data):
        """Run all operations in order and return the cleaned data."""
        for operation in self._operations:
            data = operation.process(data)
        return data

    def __len__(self):
        """Return the number of operations."""
        return len(self._operations)
