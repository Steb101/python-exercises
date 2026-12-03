# Youssef Dessouky

class blocks:
    def print_blocks(num):
        count = 1
        line_one = '+-+'
        line_two = '| |'
        line_three = '+-+-+'
        line_four = '  '
        if num == '1':
            print(line_one)
            print(line_two)
            print(line_one)
        else:
            print(line_one)
            print(line_two)
            while count != int(num):
                print(line_three)
                print(line_four * count,end="")
                print(line_two)
                print(line_four * count, end="")
                count += 1
            print(line_one)



num = input()
blocks.print_blocks(num)
