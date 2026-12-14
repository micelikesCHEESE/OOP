"""Finds and handles outliers in the number columns of a list of row dictionaries."""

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


def is_number(value):
    """Return True if the value is an int or float (and not missing)."""
    if isinstance(value, bool):
        return False
    return isinstance(value, (int, float)) and not is_missing(value)


def get_columns(data):
    """Return the column names in the order they first appear."""
    columns = []
    for row in data:
        for column in row:
            if column not in columns:
                columns.append(column)
    return columns


def get_number_columns(data):
    """Return the columns that only hold numbers (missing values are ignored)."""
    number_columns = []
    for column in get_columns(data):
        values = []
        for row in data:
            if not is_missing(row.get(column)):
                values.append(row.get(column))
        if len(values) > 0 and all(is_number(v) for v in values):
            number_columns.append(column)
    return number_columns


def get_values(data, column):
    """Return the numbers in one column, skipping missing values."""
    values = []
    for row in data:
        if is_number(row.get(column)):
            values.append(row[column])
    return values


def get_median(values):
    """Return the middle value of a list of numbers."""
    values = sorted(values)
    middle = len(values) // 2
    if len(values) % 2 == 1:
        return values[middle]
    return (values[middle - 1] + values[middle]) / 2


def get_quantile(values, q):
    """Return the q-th quantile (0 to 1) of a list of numbers."""
    values = sorted(values)
    position = (len(values) - 1) * q
    low = int(position)
    high = min(low + 1, len(values) - 1)
    return values[low] + (values[high] - values[low]) * (position - low)


def get_mean(values):
    """Return the average of a list of numbers."""
    return sum(values) / len(values)


def get_std(values):
    """Return the sample standard deviation of a list of numbers."""
    avg = get_mean(values)
    total = 0
    for v in values:
        total += (v - avg) ** 2
    return (total / (len(values) - 1)) ** 0.5


class OutlierHandler(CleaningOperation):
    """Finds and handles outliers in the number columns."""

    def __init__(self):
        """Create an OutlierHandler operation."""
        super().__init__('Outlier Handler')

    def detect_outliers(self, df, method):
        """Return a list of dicts (one per row) with True/False for each number cell.

        method is 'iqr' or 'zscore'.
        """
        if method != 'iqr' and method != 'zscore':
            raise ValueError("method must be 'iqr' or 'zscore'")

        number_columns = get_number_columns(df)

        # work out the limits for each column first
        limits = {}
        for column in number_columns:
            values = get_values(df, column)
            if method == 'iqr':
                q1 = get_quantile(values, 0.25)
                q3 = get_quantile(values, 0.75)
                iqr = q3 - q1
                limits[column] = (q1 - 1.5 * iqr, q3 + 1.5 * iqr)
            else:
                if len(values) < 2 or get_std(values) == 0:
                    limits[column] = None
                else:
                    limits[column] = (get_mean(values), get_std(values))

        # then check every number cell
        outliers = []
        for row in df:
            flags = {}
            for column in number_columns:
                value = row.get(column)
                limit = limits[column]
                if not is_number(value) or limit is None:
                    flags[column] = False
                elif method == 'iqr':
                    flags[column] = value < limit[0] or value > limit[1]
                else:
                    z = (value - limit[0]) / limit[1]
                    flags[column] = abs(z) > 3
            outliers.append(flags)
        return outliers

    def handle_outliers(self, df, method, action):
        """Remove outliers or replace them. action is 'remove' or 'median'."""
        if action != 'remove' and action != 'median':
            raise ValueError("action must be 'remove' or 'median'")

        outliers = self.detect_outliers(df, method)

        if action == 'remove':
            result = []
            for i in range(len(df)):
                if not any(outliers[i].values()):
                    result.append(df[i])
            return result

        # action == 'median'
        result = [dict(row) for row in df]  # copy, so the original data is not changed
        for column in get_number_columns(df):
            column_median = get_median(get_values(df, column))
            for i in range(len(result)):
                if outliers[i][column]:
                    result[i][column] = column_median
        return result

    def process(self, data):
        """Remove outliers using the IQR method."""
        return self.handle_outliers(data, 'iqr', 'remove')
