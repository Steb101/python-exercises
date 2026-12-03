#Youssef Dessouky

class calc:
    def __init__(self) -> None:
        pass
    def calculate(line):
        lis =  []
        ans = ''
        for var in line.split():
            if var.isdigit():
                lis.append((var))
            else:
                if var == '+':
                    ans = float(lis[-2]) + float(lis[-1])
                elif var == '-':
                    ans = float(lis[-2]) - float(lis[-1])
                elif var == '*':
                    ans = float(lis[-2]) * float(lis[-1])
                elif var == '/':
                    ans = float(lis[-2]) / float(lis[-1])
                lis.pop()
                lis.pop()
                lis.append(str(ans))
        lis = [var for var in lis if var]
        return lis
