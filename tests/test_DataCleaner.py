"""Tests for DataCleaner. Run with: python -m unittest test_DataCleaner -v"""

import unittest

from MopPy.DataCleaner import DataCleaner
from MopPy.MissingValue import MissingValue
from MopPy.Duplicate import Duplicate
from MopPy.CleanText import CleanText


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

    def test_start_with_list_of_classes(self):
        cleaner = DataCleaner([CleanText, MissingValue, Duplicate])
        self.assertEqual(len(cleaner), 3)
        self.assertEqual(cleaner.operations[0], CleanText())

    def test_start_with_list_of_objects(self):
        cleaner = DataCleaner([CleanText(), MissingValue()])
        self.assertEqual(len(cleaner), 2)

    def test_start_with_mixed_list(self):
        cleaner = DataCleaner([CleanText, MissingValue()])
        self.assertEqual(len(cleaner), 2)

    def test_start_with_bad_item_in_list(self):
        with self.assertRaises(TypeError):
            DataCleaner([CleanText, 'not an operation'])

    def test_start_with_class_that_is_not_an_operation(self):
        with self.assertRaises(TypeError):
            DataCleaner([int])

    def test_add_operation_accepts_a_class(self):
        self.cleaner.add_operation(Duplicate)
        self.assertEqual(self.cleaner.operations[0], Duplicate())

    def test_clean_dataset_with_list_of_classes(self):
        cleaner = DataCleaner([CleanText, MissingValue, Duplicate])
        data = [
            {'name': ' Ann ', 'age': 1},
            {'name': 'Ann', 'age': 1},
            {'name': 'Bob', 'age': None},
        ]
        self.assertEqual(cleaner.clean_dataset(data), [{'name': 'Ann', 'age': 1}])

    def test_clean_dataset_with_no_operations(self):
        data = [{'a': 1}]
        self.assertEqual(self.cleaner.clean_dataset(data), data)


if _name_ == '_main_':
    unittest.main()
