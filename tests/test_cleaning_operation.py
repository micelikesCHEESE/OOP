import unittest

from CleaningOperation import CleaningOperation


class SampleCleaningOperation(CleaningOperation):
    """Concrete class for testing CleaningOperation."""

    def process(self, data):
        return data


class CleaningOperationTests(unittest.TestCase):
    """Unit tests for the CleaningOperation parent class."""

    def test_abstract_operation_rejects_direct_instance(self):
        with self.assertRaises(TypeError):
            CleaningOperation("Test Operation")

    def test_missing_process_method_rejects_child_instance(self):
        class IncompleteOperation(CleaningOperation):
            pass

        with self.assertRaises(TypeError):
            IncompleteOperation("Incomplete")

    def test_valid_child_operation_initialization(self):
        operation = SampleCleaningOperation("Sample")
        self.assertIsInstance(operation, CleaningOperation)

    def test_operation_name_returns_correct_value(self):
        operation = SampleCleaningOperation("Sample")
        self.assertEqual(operation.name, "Sample")

    def test_operation_name_is_read_only(self):
        operation = SampleCleaningOperation("Sample")

        with self.assertRaises(AttributeError):
            operation.name = "Changed"

    def test_string_representation_of_operation(self):
        operation = SampleCleaningOperation("Cleaning")
        self.assertEqual(repr(operation), "SampleCleaningOperation(Cleaning)")

    def test_operations_with_identical_names_are_equal(self):
        first = SampleCleaningOperation("Remove Duplicates")
        second = SampleCleaningOperation("Remove Duplicates")

        self.assertEqual(first, second)

    def test_operations_with_different_names_are_not_equal(self):
        first = SampleCleaningOperation("Missing Values")
        second = SampleCleaningOperation("Outlier Handler")

        self.assertNotEqual(first, second)

    def test_operation_is_not_equal_to_string(self):
        operation = SampleCleaningOperation("Cleaning")

        self.assertNotEqual(operation, "Cleaning")


if __name__ == "__main__":
    unittest.main()
