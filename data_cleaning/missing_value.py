"""Handles missing values."""

from .cleaning_operation import CleaningOperation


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
