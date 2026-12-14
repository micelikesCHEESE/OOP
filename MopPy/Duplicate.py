"""Handles duplicate rows in a list of row dictionaries."""

from .CleaningOperation import CleaningOperation


def get_columns(data):
    """Return the column names in the order they first appear."""
    columns = []
    for row in data:
        for column in row:
            if column not in columns:
                columns.append(column)
    return columns


class Duplicate(CleaningOperation):
    """Handles duplicate rows in a list of row dictionaries."""

    def __init__(self):
        """Create a Duplicate operation."""
        super().__init__('Duplicate')

    def detect_duplicates(self, data):
        """Return the number of duplicate rows."""
        return len(data) - len(self.remove_duplicates(data))

    def remove_duplicates(self, data):
        """Return the data without duplicate rows (the first copy is kept)."""
        columns = get_columns(data)
        seen = []
        result = []
        for row in data:
            values = [row.get(column) for column in columns]
            if values not in seen:
                seen.append(values)
                result.append(row)
        return result

    def process(self, data):
        """Remove the duplicate rows."""
        return self.remove_duplicates(data)
