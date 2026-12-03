#lab3.py

# Starter code for lab 3 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.
# Please see the README in this repository for the requirements of this lab exercise

# Youssef Dessouky 
from pathlib import Path
import sys

def create_file():
    path = Path("C:Users\youyo\Downloads\Pynote.txt")
    if path.exists() == True:
        with open("Pynote.txt", "r") as f:
            f = open("Pynote.txt", "a")
    elif path.exists() == False:
        f = open("Pynote.txt", "w")
    return f
    


def add_notes():
    print("Welcome to Pynotes!")
    f = create_file()
    notes = ' '
    while 'q' not in notes:
        print("Would you like to add more notes ?(q to quit):")
        notes = str(input())
        f.write(notes)
        f.write('\n')
    f.close()


def read_file():
    f = open("Pynote.txt", "r")
    print("here are your past notes:")
    print(f.read())
    f.close()


if __name__ == "__main__":
    read_file()
    add_notes()
    



    



