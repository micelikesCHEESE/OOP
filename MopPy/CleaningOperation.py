"""The abstract parent class for all cleaning operations."""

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
