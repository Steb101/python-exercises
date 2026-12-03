from pathlib import Path
import sys 

original_file = sys.argv[3]
new_file = sys.argv[4]

def main():
    with open(original_file, "r") as incoming:
        info = incoming.read()
        with open(new_file, "w") as outcome:
            new_info = info[::-1]
            outcome.write(new_info)
    
if __name__ == "__main__":
    main()