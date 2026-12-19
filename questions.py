class Questions:
    DEFAULT_VALUE = 0
    _white_t = DEFAULT_VALUE
    _green_t = DEFAULT_VALUE
    _yellow_t = DEFAULT_VALUE
    _oolong_t = DEFAULT_VALUE
    _black_t = DEFAULT_VALUE

    def __init__(self, ans, wt, gt, yt, ot, bt):
        '''Input properties according to the order of how much
        points you'd like to add'''
        self._tea_order = [wt,gt,yt,ot,bt]
        self._tea_order.sort()


def options():
    print("1. Absolutely not")
    print("2. No")
    print("3. Neutral")
    print("4. Yes")
    print("5. Yes, Absolutely")

def question_1():
    print("Are you fine with bitter drinks?")
    options()
    answer = int(input("Input number only: "))
    point = Questions(ans = answer, wt = 1,yt = 2,ot = 3,gt = 4,bt = 5)
    # questions should then calculate the score according to the ranking of the teas


def ask_questions():
    print("you have asked questions!")
    question_1()

