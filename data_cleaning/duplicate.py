"""Handles duplicate rows."""

from .cleaning_operation import CleaningOperation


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
