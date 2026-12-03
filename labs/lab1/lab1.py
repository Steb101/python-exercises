# lab1.py

# Starter code for lab 1 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.
# Please see the README in this repository for the requirements of this lab exercise

#Youssef Dessouky
#Welcome to ICS 32 PyCalc!
def calc_num(num1, num2, operator):
    if operator == 'x':
        new_num = num1 * num2
    elif operator == '-':
        new_num = num1 - num2
    elif operator == '+':
        new_num = num1 + num2
    return new_num



print("Enter your first operand:")
first_num = int(input())
print("Enter your second operand")
second_num = int(input())
print("Enter your desired operator (+, -, or x)")
operator = input()
new_num = calc_num(first_num, second_num, operator)
print(f"The result of your calculation is:{new_num}")