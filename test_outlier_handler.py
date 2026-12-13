import unittest

from data_cleaning import OutlierHandler


class TestOutlierHandler(unittest.TestCase):
    """Tests for OutlierHandler."""

    def setUp(self):
        self.op = OutlierHandler()
        # 100 is the only outlier with the IQR method
        self.data = [
            {'age': 10, 'name': 'a'},
            {'age': 12, 'name': 'b'},
            {'age': 11, 'name': 'c'},
            {'age': 13, 'name': 'd'},
            {'age': 12, 'name': 'e'},
            {'age': 100, 'name': 'f'},
        ]

    def test_detect_outliers_iqr(self):
        flags = self.op.detect_outliers(self.data, 'iqr')
        self.assertEqual([f['age'] for f in flags],
                         [False, False, False, False, False, True])

    def test_detect_outliers_ignores_text_columns(self):
        flags = self.op.detect_outliers(self.data, 'iqr')
        self.assertNotIn('name', flags[0])

    def test_detect_outliers_zscore(self):
        data = [{'v': 10} for _ in range(19)] + [{'v': 100}]
        flags = self.op.detect_outliers(data, 'zscore')
        self.assertTrue(flags[-1]['v'])
        self.assertFalse(any(f['v'] for f in flags[:-1]))

    def test_zscore_with_same_values_has_no_outliers(self):
        data = [{'v': 5} for _ in range(5)]
        flags = self.op.detect_outliers(data, 'zscore')
        self.assertFalse(any(f['v'] for f in flags))

    def test_detect_outliers_bad_method(self):
        with self.assertRaises(ValueError):
            self.op.detect_outliers(self.data, 'bad')

    def test_handle_outliers_remove(self):
        result = self.op.handle_outliers(self.data, 'iqr', 'remove')
        self.assertEqual(len(result), 5)
        self.assertNotIn(100, [row['age'] for row in result])

    def test_handle_outliers_median(self):
        result = self.op.handle_outliers(self.data, 'iqr', 'median')
        self.assertEqual(len(result), 6)
        self.assertEqual(result[-1]['age'], 12)

    def test_handle_outliers_median_does_not_change_original(self):
        self.op.handle_outliers(self.data, 'iqr', 'median')
        self.assertEqual(self.data[-1]['age'], 100)

    def test_handle_outliers_bad_action(self):
        with self.assertRaises(ValueError):
            self.op.handle_outliers(self.data, 'iqr', 'bad')

    def test_process_removes_outliers_with_iqr(self):
        result = self.op.process(self.data)
        self.assertEqual(len(result), 5)


if _name_ == '_main_':
    unittest.main()
