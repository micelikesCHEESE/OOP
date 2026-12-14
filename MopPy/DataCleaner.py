"""Runs a list of cleaning operations on a dataset."""

from .CleaningOperation import CleaningOperation
from .MissingValue import MissingValue
from .Duplicate import Duplicate
from .CleanText import CleanText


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
