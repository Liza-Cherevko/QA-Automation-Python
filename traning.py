import unittest
from task import sum_calculation_01
from hw_12 import func_2


class TestSumCalculation(unittest.TestCase):
    def test_positive_numbers(self):
     self.assertEqual(sum_calculation_01 (5,10), 15)

    def test_negative_numbers(self):
     self.assertEqual(sum_calculation_01 (-5,-10), -15)

class TestStringcalCulation(unittest.TestCase):
      def test_invalid_value(self):
         self.assertEqual(func_2(['qwerty1,2,3']), ['Не можу це зробити!'])
      
      def test_negative_value(self):
         self.assertEqual(func_2(['-1,-2,-3']),[-6])
    

