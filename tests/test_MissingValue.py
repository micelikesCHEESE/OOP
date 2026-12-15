import unittest

from MopPy import MissingValue
class TestMissingValue(unittest.TestCase):
    """Tests for MissingValue."""

    def setUp(self):
        self.op = MissingValue()
        self.data = [
            {'a': 1, 'b': 'x'},
            {'a': None, 'b': 'y'},
            {'a': 3, 'b': ''},
            {'a': float('nan'), 'b': 'z'},
        ]

    def test_detect_missing_values(self):
        self.assertEqual(self.op.detect_missing_values(self.data), {'a': 2, 'b': 1})

    def test_detect_with_no_missing_values(self):
        data = [{'a': 1}, {'a': 2}]
        self.assertEqual(self.op.detect_missing_values(data), {'a': 0})

    def test_process_drops_rows_with_missing_values(self):
        self.assertEqual(self.op.process(self.data), [{'a': 1, 'b': 'x'}])

    def test_process_keeps_complete_data(self):
        data = [{'a': 1}, {'a': 2}]
        self.assertEqual(self.op.process(data), data)

    def test_process_empty_data(self):
        self.assertEqual(self.op.process([]), [])
