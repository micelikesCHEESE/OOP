"""Cleans text columns."""

import pandas as pd
from .cleaning_operation import CleaningOperation


class CleanText(CleaningOperation):
    """Cleans the text columns in a DataFrame."""

    def __init__(self):
        """Create a CleanText operation."""
        super().__init__('Clean Text')

    def remove_extra_spaces(self, data):
        """Remove extra spaces from all text columns."""
        data = data.copy()
        for col in data.columns:
            if pd.api.types.is_string_dtype(data[col]):
                data[col] = data[col].str.strip().str.replace(r'\s+', ' ', regex=True)
        return data

    def process(self, data):
        """Remove extra spaces from the text columns."""
        return self.remove_extra_spaces(data)
