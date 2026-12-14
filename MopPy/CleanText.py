from .CleaningOperation import CleaningOperation


class CleanText(CleaningOperation):
    """Cleans the text values in a list of row dictionaries."""

    def __init__(self):
        """Create a CleanText operation."""
        super().__init__('Clean Text')

    def remove_extra_spaces(self, data):
        """Remove extra spaces from all text values."""
        result = []
        for row in data:
            new_row = dict(row)  # copy, so the original data is not changed
            for column in new_row:
                if isinstance(new_row[column], str):
                    new_row[column] = ' '.join(new_row[column].split())
            result.append(new_row)
        return result

    def process(self, data):
        """Remove extra spaces from the text values."""
        return self.remove_extra_spaces(data)
