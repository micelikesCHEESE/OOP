import unittest

from data_cleaning import CleanText


class TestCleanText(unittest.TestCase):
    """Tests for CleanText."""

    def setUp(self):
        self.op = CleanText()

    def test_remove_extra_spaces(self):
        data = [{'name': '  Ann   Lee ', 'age': 5}]
        result = self.op.remove_extra_spaces(data)
        self.assertEqual(result, [{'name': 'Ann Lee', 'age': 5}])

    def test_numbers_are_not_changed(self):
        result = self.op.remove_extra_spaces([{'age': 5}])
        self.assertEqual(result[0]['age'], 5)

    def test_original_data_is_not_changed(self):
        data = [{'name': '  Ann  '}]
        self.op.remove_extra_spaces(data)
        self.assertEqual(data, [{'name': '  Ann  '}])

    def test_process(self):
        result = self.op.process([{'name': ' Bob   Ray'}])
        self.assertEqual(result, [{'name': 'Bob Ray'}])

    def test_empty_data(self):
        self.assertEqual(self.op.process([]), [])


if _name_ == '_main_':
    unittest.main()
