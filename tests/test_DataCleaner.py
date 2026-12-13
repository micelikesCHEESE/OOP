import unittest

from MopPY import (
    DataCleaner,
    MissingValue,
    Duplicate,
    CleanText,
)

class TestDataCleaner(unittest.TestCase):
    """Tests for DataCleaner."""

    def setUp(self):
        self.cleaner = DataCleaner()

    def test_starts_empty(self):
        self.assertEqual(len(self.cleaner), 0)
        self.assertEqual(self.cleaner.operations, ())

    def test_add_operation(self):
        self.cleaner.add_operation(MissingValue())
        self.assertEqual(len(self.cleaner), 1)
        self.assertEqual(self.cleaner.operations[0], MissingValue())

    def test_add_operation_rejects_other_types(self):
        with self.assertRaises(TypeError):
            self.cleaner.add_operation('not an operation')

    def test_operations_is_a_tuple(self):
        self.assertIsInstance(self.cleaner.operations, tuple)

    def test_clean_dataset_runs_all_operations_in_order(self):
        self.cleaner.add_operation(CleanText())
        self.cleaner.add_operation(MissingValue())
        self.cleaner.add_operation(Duplicate())
        data = [
            {'name': ' Ann ', 'age': 1},
            {'name': 'Ann', 'age': 1},
            {'name': 'Bob', 'age': None},
        ]
        self.assertEqual(self.cleaner.clean_dataset(data), [{'name': 'Ann', 'age': 1}])

    def test_clean_dataset_with_no_operations(self):
        data = [{'a': 1}]
        self.assertEqual(self.cleaner.clean_dataset(data), data)


if _name_ == '_main_':
    unittest.main()
