import unittest

from CleaningOperation import CleaningOperation


class Dummy(CleaningOperation):
    """A small child class, only used for testing."""

    def process(self, data):
        return data


class TestCleaningOperation(unittest.TestCase):
    """Tests for the abstract parent class."""

    def test_cannot_create_abstract_class(self):
        with self.assertRaises(TypeError):
            CleaningOperation('Something')

    def test_child_without_process_cannot_be_created(self):
        class Bad(CleaningOperation):
            pass

        with self.assertRaises(TypeError):
            Bad('Bad')

    def test_child_with_process_can_be_created(self):
        self.assertIsInstance(Dummy('Dummy'), CleaningOperation)

    def test_name_property(self):
        self.assertEqual(Dummy('Dummy').name, 'Dummy')

    def test_name_cannot_be_changed(self):
        op = Dummy('Dummy')
        with self.assertRaises(AttributeError):
            op.name = 'Other'

    def test_repr(self):
        self.assertEqual(repr(Dummy('My Op')), 'Dummy(My Op)')

    def test_equal_when_same_name(self):
        self.assertEqual(Dummy('A'), Dummy('A'))

    def test_not_equal_when_different_name(self):
        self.assertNotEqual(Dummy('A'), Dummy('B'))

    def test_not_equal_to_other_type(self):
        self.assertNotEqual(Dummy('A'), 'A')


if __name__ == '__main__':
    unittest.main()
