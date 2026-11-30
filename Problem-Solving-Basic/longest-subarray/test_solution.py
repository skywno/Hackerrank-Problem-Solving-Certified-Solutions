import unittest

from solution import longestSubarray


class TestLongestSubarray(unittest.TestCase):
    def test_sample_all_distinct(self):
        self.assertEqual(longestSubarray([1, 2, 3, 4, 5]), 2)

    def test_sample_repeated_pair(self):
        self.assertEqual(longestSubarray([2, 2, 1]), 3)

    def test_example_window_in_the_middle(self):
        self.assertEqual(longestSubarray([0, 1, 2, 1, 2, 3]), 4)

    def test_example_gap_larger_than_one(self):
        self.assertEqual(longestSubarray([1, 1, 3, 3, 2, 2]), 4)

    def test_single_element(self):
        self.assertEqual(longestSubarray([7]), 1)

    def test_all_values_equal(self):
        self.assertEqual(longestSubarray([4, 4, 4, 4]), 4)

    def test_whole_array_uses_two_adjacent_values(self):
        self.assertEqual(longestSubarray([5, 6, 5, 6, 5]), 5)

    def test_values_differ_by_two(self):
        self.assertEqual(longestSubarray([1, 3, 1, 3]), 1)

    def test_valid_run_between_outliers(self):
        self.assertEqual(longestSubarray([1, 10, 5, 6, 5, 6, 5, 9]), 5)

    def test_strictly_decreasing_by_one(self):
        self.assertEqual(longestSubarray([3, 2, 1, 0]), 2)

    def test_long_run_then_a_third_value(self):
        self.assertEqual(longestSubarray([8, 8, 9, 9, 9, 8, 7]), 6)

    def test_large_values(self):
        self.assertEqual(longestSubarray([10**9, 10**9 - 1, 10**9]), 3)

    def test_best_window_is_not_a_prefix_or_suffix(self):
        self.assertEqual(longestSubarray([1, 2, 2, 3, 3, 3, 2, 2, 1]), 7)


if __name__ == "__main__":
    unittest.main()
