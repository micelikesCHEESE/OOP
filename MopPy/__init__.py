"""Data cleaning package: simple cleaning tools for a list of row dictionaries."""

__version__ = '0.1.0'

from .CleaningOperation import CleaningOperation
from .MissingValue import MissingValue
from .Duplicate import Duplicate
from .CleanText import CleanText
from .OutlierHandler import OutlierHandler
from .DataCleaner import DataCleaner

__all__ = [
    '__version__',
    'CleaningOperation',
    'MissingValue',
    'Duplicate',
    'CleanText',
    'OutlierHandler',
    'DataCleaner',
]
