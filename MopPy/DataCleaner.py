"""Runs a list of cleaning operations on a dataset."""

from .CleaningOperation import CleaningOperation
from .MissingValue import MissingValue
from .Duplicate import Duplicate
from .CleanText import CleanText


class DataCleaner:
    """Holds a list of cleaning operations and runs them on a dataset."""

    def __init__(self, operations=None):
        self._operations = []
        if operations is not None:
            for operation in operations:
                self.add_operation(operation)

    @property
    def operations(self):
        return tuple(self._operations)

    def add_operation(self, operation):
        if isinstance(operation, type) and issubclass(operation, CleaningOperation):
            operation = operation()  # a class was given, so make an object from it
        if not isinstance(operation, CleaningOperation):
            raise TypeError('operation must be a CleaningOperation')
        self._operations.append(operation)

    def clean_dataset(self, data):
        for operation in self._operations:
            data = operation.process(data)
        return data

    def __len__(self):
        return len(self._operations)
