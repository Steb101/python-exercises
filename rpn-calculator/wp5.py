#Youssef Dessouky

import sys
from rpn_calculator import calc


def rpn():
    with open(sys.argv[1], 'r') as rpn, open(sys.argv[2], 'w') as answers:
        for line in rpn:
            lis = calc.calculate(line)
            for num in lis:
                if (len(num)) >= 1:
                    answers.write((num)+'\n')


if __name__ == '__main__':
    rpn()
