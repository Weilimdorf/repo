"""
单元测试 - 冒泡排序
"""
import unittest
from bubble_sort import bubble_sort, BubbleSort


class TestBubbleSortFunction(unittest.TestCase):
    """测试 bubble_sort 函数"""

    def test_normal_case(self):
        """测试普通情况"""
        arr = [64, 34, 25, 12, 22, 11, 90]
        result = bubble_sort(arr)
        self.assertEqual(result, [11, 12, 22, 25, 34, 64, 90])

    def test_empty_array(self):
        """测试空数组"""
        arr = []
        result = bubble_sort(arr)
        self.assertEqual(result, [])

    def test_single_element(self):
        """测试单元素数组"""
        arr = [42]
        result = bubble_sort(arr)
        self.assertEqual(result, [42])

    def test_already_sorted(self):
        """测试已排序的数组"""
        arr = [1, 2, 3, 4, 5]
        result = bubble_sort(arr)
        self.assertEqual(result, [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        """测试反向排序的数组"""
        arr = [5, 4, 3, 2, 1]
        result = bubble_sort(arr)
        self.assertEqual(result, [1, 2, 3, 4, 5])

    def test_with_duplicates(self):
        """测试包含重复元素的数组"""
        arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        result = bubble_sort(arr)
        self.assertEqual(result, [1, 1, 2, 3, 3, 4, 5, 5, 5, 6, 9])

    def test_negative_numbers(self):
        """测试包含负数的数组"""
        arr = [-5, 3, -2, 0, 7, -1]
        result = bubble_sort(arr)
        self.assertEqual(result, [-5, -2, -1, 0, 3, 7])

    def test_mixed_positive_negative(self):
        """测试正负数混合"""
        arr = [0, -1, 5, -10, 3, -3, 8]
        result = bubble_sort(arr)
        self.assertEqual(result, [-10, -3, -1, 0, 3, 5, 8])

    def test_original_array_unchanged(self):
        """测试原数组不被修改"""
        arr = [64, 34, 25]
        arr_copy = arr.copy()
        bubble_sort(arr)
        self.assertEqual(arr, arr_copy)

    def test_returns_new_list(self):
        """测试返回新列表而非修改原列表"""
        arr = [3, 1, 2]
        result = bubble_sort(arr)
        self.assertIsNot(result, arr)


class TestBubbleSortClass(unittest.TestCase):
    """测试 BubbleSort 类"""

    def setUp(self):
        self.sorter = BubbleSort([64, 34, 25, 12, 22, 11, 90])

    def test_sort_method(self):
        """测试 sort 方法"""
        result = self.sorter.sort()
        self.assertEqual(result, [11, 12, 22, 25, 34, 64, 90])

    def test_sorted_data_property(self):
        """测试 sorted_data 属性"""
        result = self.sorter.sorted_data
        self.assertEqual(result, [11, 12, 22, 25, 34, 64, 90])

    def test_original_data_unchanged(self):
        """测试原始数据不被修改"""
        original = self.sorter.data.copy()
        self.sorter.sort()
        self.assertEqual(self.sorter.data, original)


if __name__ == "__main__":
    unittest.main()