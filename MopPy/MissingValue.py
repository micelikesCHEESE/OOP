"""Handles missing values in a list of row dictionaries."""

from .CleaningOperation import CleaningOperation


def is_missing(value):
    """Return True if the value is None, NaN or empty text."""
    if value is None:
        return True
    if isinstance(value, float) and value != value:  # NaN is not equal to itself
        return True
    if isinstance(value, str) and value.strip() == '':
        return True
    return False


def get_columns(data):
    """Return the column names in the order they first appear."""
    columns = []
    for row in data:
        for column in row:
            if column not in columns:
                columns.append(column)
    return columns


class MissingValue(CleaningOperation):
    """Handles missing values in a list of row dictionaries."""

    def __init__(self):
        """Create a MissingValue operation."""
        super().__init__('Missing Value')

    def detect_missing_values(self, data):
        """Return a dict with the number of missing values in each column."""
        counts = {}
        for column in get_columns(data):
            counts[column] = 0
        for row in data:
            for column in counts:
                if is_missing(row.get(column)):
                    counts[column] += 1
        return counts

    def process(self, data):
        """Drop the rows that have missing values."""
        columns = get_columns(data)
        result = []
        for row in data:
            has_missing = False
            for column in columns:
                if is_missing(row.get(column)):
                    has_missing = True
            if not has_missing:
                result.append(row)
        return result
