
import unittest
from controller import is_overloaded, is_blocked, next_floor


class TestElevator(unittest.TestCase):

    def test_normal_weight(self):
        self.assertFalse(is_overloaded(300))

    def test_maximum_weight(self):
        self.assertFalse(is_overloaded(500))

    def test_overload(self):
        self.assertTrue(is_overloaded(501))

    def test_normal_operation(self):
        self.assertFalse(is_blocked(300, False))

    def test_motor_fault(self):
        self.assertTrue(is_blocked(300, True))

    def test_overload_block(self):
        self.assertTrue(is_blocked(600, False))

    def test_combined_faults(self):
        self.assertTrue(is_blocked(600, True))

    def test_move_up(self):
        self.assertEqual(next_floor(0, 4), 1)

    def test_move_down(self):
        self.assertEqual(next_floor(4, 0), 3)

    def test_arrival(self):
        self.assertEqual(next_floor(2, 2), 2)


if __name__ == "__main__":
    unittest.main()
