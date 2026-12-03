from pathlib import Path
import sys
def main():
    folders = []
    directories = []
    run = sys.argv[1]
    input1 = sys.argv[2]
    option = sys.argv[3]
    input2 = sys.argv[4]
    if "Q" in run:
        break
    elif "Q" not in run:
        path = Path(input1)
        f = open("Pynote.txt", "r")
        if option == ' ':
            print(f.read())
        elif option == '-r':
            for content in path.iterdir():
                if content.is_file():
                    folders.append(content)

    

if __name__ == "__main__":
    main()