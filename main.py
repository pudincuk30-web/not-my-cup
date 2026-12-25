import sys
from questions import Question
from teactionary import open_teactionary


def main():
    while True:
        greet_user()
        choice = int(input("Input 1, 2 , or 3: ").strip())

        match choice:
            case 1:
                ask_questions()
            case 2:
                open_teactionary()
            case 3:
                sys.exit("Program exitted successfully")


def greet_user():
    print("\nWelcome to not my cup! a program I made to feed my current hyperfixation on tea!")
    print("You may enter a quiz to find your perfect type of tea,")
    print("Or you may look into the dictionary to find out more about the teas that I've registered! \n")
    print("Options:")
    print("1. Find your tea type")
    print("2. Enter the teactionary")
    print("3. Exit")

def ask_questions():
    
if __name__ == "__main__":
    main()