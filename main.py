import sys
import csv
from questions import Question
from teactionary import open_teactionary


def main():
    while True:
        greet_user()
        choice = int(input("Input 1, 2 , or 3: ").strip())

        match choice:
            case 1:
                if confirm_quiz() == True:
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

def confirm_quiz():
    while True:
        print("\nWelcome to the tea quiz! \nThere will be ten questions which you will answer \nwith a spectrum from most agree in the left to most disagree in the right.\n")
        print( "{:^70}".format("1, 2, 3, 4, 5"))
        print("{:^70}".format("<- Most agree   Most disagree->"))
        print("once the tests are over, the program will calculate a tea which fits you the most!")
        print("Proceed?")
        print("1. Proceed   2. Go back")
        try:
            answer = int(input().strip())
        except ValueError:
            pass
        if answer in (1,2):
            return True


def ask_questions():
    with open("question_spreadsheet.csv", newline= "") as csvfile:
        questions = csv.DictReader(csvfile)
        scores = []
        for rownum, row in enumerate(questions):
            weight_list = []
            for key in row:
                if key != "QUESTIONS":
                    weight_list.append({"option": key, "weight": int(row[key])})
            question = Question(weight_list)

            print(f"{rownum + 1}. {row["QUESTIONS"]}")
            print("{:^70}".format("1 2 3 4 5"))
            print("{:^70}".format("<- Most agree   Most disagree->"))
            question.set_score(int(input("Your answer: ")))
            scores.append(question)
        score_sum = Question.sum(scores)
        print(score_sum.weighted)

    
if __name__ == "__main__":
    main()