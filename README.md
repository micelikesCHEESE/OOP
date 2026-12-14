# MopPy
MopPy: an object-oriented Python package that mops up messy pandas DataFrames. Handles missing values, duplicates, messy text, and outliers in one pipeline.

## Features

| Operation | What it does |
|---|---|
| **Missing values** | Detects missing values per column and cleans them up |
| **Duplicates** | Counts duplicate rows and removes them |
| **Text cleaning** | Removes extra spaces from text columns |
| **Outliers** | Detects outliers and handles them using a chosen method and action |

Every operation follows the same interface (`process(data)`), so they are easy to mix, match, and extend.

---

## Installation

```bash
git clone https://github.com/<your-username>/moppy.git
cd moppy
pip install -r requirements.txt
```

**Requirements:** Python 3.8+ and `pandas` (plus `numpy` for outlier detection).

---

## Quick Start

```python
import pandas as pd
from MopPy import (
    DataCleaner,
    MissingValue,
    Duplicate,
    CleanText,
    OutlierHandler,
)

df = pd.read_csv("messy_data.csv")

# 1. Create the cleaner with the operations you want, in order
cleaner = DataCleaner([
    CleanText,
    MissingValue,
    Duplicate,
    OutlierHandler,
])

# 2. Mop it up!
clean_df = cleaner.clean_dataset(df)

print(len(cleaner))   # number of operations in the pipeline
```

---

### Using a single operation

Each operation also works on its own:

```python
dupes = Duplicate()
print(dupes.detect_duplicates(df))   # number of duplicate rows
df = dupes.remove_duplicates(df)

missing = MissingValue()
print(missing.detect_missing_values(df))   # Series of missing counts per column

outliers = OutlierHandler()
flagged = outliers.detect_outliers(df, method="iqr")
df = outliers.handle_outliers(df, method="iqr", action="remove")
```

---

## How It Works

MopPy is built around a simple composition design:

- **`DataCleaner`** is the pipeline. It holds a list of cleaning operations and runs them in order on your dataset.
- **`CleaningOperation`** is an abstract base class. Every cleaning operation inherits from it and implements `process(data)`.
- Each concrete operation (`MissingValue`, `Duplicate`, `CleanText`, `OutlierHandler`) is one small, focused cleaning step.

```
DataCleaner  1 ◆────── 0..*  CleaningOperation  «abstract»
                                    ▲
        ┌────────────┬──────────────┼───────────────┐
 MissingValue    Duplicate     CleanText   OutlierHandler
```

### Class reference

**`DataCleaner`**

| Member | Description |
|---|---|
| `operations` | Read-only tuple of the operations in the pipeline |
| `add_operation(operation)` | Adds a cleaning operation to the pipeline |
| `clean_dataset(data)` | Runs every operation in order and returns the cleaned `DataFrame` |
| `len()` | Number of operations in the pipeline |

**`CleaningOperation`** (abstract)

| Member | Description |
|---|---|
| `name` | Name of the operation |
| `process(data)` | Applies the operation and returns a `DataFrame` |
| `repr()` / `eq(other)` | String representation and equality comparison |

**Operations**

| Class | Methods |
|---|---|
| `MissingValue` | `detect_missing_values(data)`, `process(data)` |
| `Duplicate` | `detect_duplicates(data)`, `remove_duplicates(data)`, `process(data)` |
| `CleanText` | `remove_extra_spaces(data)`, `process(data)` |
| `OutlierHandler` | `detect_outliers(df, method)`, `handle_outliers(df, method, action)`, `process(data)` |

---

## Extending MopPy

Need a new kind of cleanup? Subclass `CleaningOperation` and implement `process`:

```python
from MopPy import CleaningOperation

class LowercaseColumns(CleaningOperation):
    def process(self, data):
        data = data.copy()
        data.columns = [c.lower() for c in data.columns]
        return data

cleaner.add_operation(LowercaseColumns())
```

---

## Project Structure

```
OOP/
├── MopPy/
│   ├── DataCleaner.py
│   ├── CleaningOperation.py
│   ├── MissingValue.py
│   ├── Duplicate.py
│   ├── CleanText.py
│   └── OutlierHandler.py
├── docs/
│   ├── G2_DATA_CLEANER_UML.png
├── tests/
│   ├── test_CleaningOperation.py
│   ├── test_DataCleaner.py
│   ├── test_DataText.py
│   ├── test_Duplicate.py
│   ├── test_MissingValue.py
│   ├── test_OutlierHandler.py
├── LICENSE.md
└── README.md
```

---


## Members

**Group 2**: 
- Lapas, Michieka A.
- Buadlart, Era Mae A.
- Jamilla, Mark Anthony C.
- Luzana, Rheanna Gissella V.
- Pacquiao, Cristie Jean

