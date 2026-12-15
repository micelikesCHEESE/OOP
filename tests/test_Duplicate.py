import unittest

from MopPy import Duplicate


class TestDuplicate(unittest.TestCase):
    """Tests for Duplicate."""

    def setUp(self):
        self.op = Duplicate()
        self.data = [{'a': 1}, {'a': 1}, {'a': 2}, {'a': 1}]

    def test_detect_duplicates(self):
        self.assertEqual(self.op.detect_duplicates(self.data), 2)

    def test_detect_no_duplicates(self):
        self.assertEqual(self.op.detect_duplicates([{'a': 1}, {'a': 2}]), 0)

    def test_remove_duplicates_keeps_first_copy(self):
        self.assertEqual(self.op.remove_duplicates(self.data), [{'a': 1}, {'a': 2}])

    def test_process_removes_duplicates(self):
        self.assertEqual(self.op.process(self.data), [{'a': 1}, {'a': 2}])

    def test_empty_data(self):
        self.assertEqual(self.op.process([]), [])


if _name_ == '_main_':
    unittest.main()
