#Youssef Dessouky

import subprocess
import unittest

class CalcTest(unittest.TestCase):
    def test_calc(self):
        test_cases = [
            ('10 5 6 - +', '9.0\n'),
            ('1 15 6 5 + - * 2 +', '6.0\n'),
            ('30 5 4 + *', '270.0\n'),
            ('199 6 5 * /', '6.633333333333334\n'),
            ('15 6 5 + / 5 +', '6.363636363636363\n'),
            ('141 15 1 - +', '155.0\n'),
        ]
        with open('instructions.rpn', 'w') as instructions:
            for expression, _ in test_cases:
                instructions.write(expression + '\n')

        subprocess.run(['python', 'wp5.py', 'instructions.rpn', 'results.txt'])

        with open('results.txt', 'r') as results_file:
            for _, expected_result in test_cases:
                output_result = results_file.readline()
                self.assertEqual(output_result, expected_result)

if __name__ == '__main__':
    unittest.main()
