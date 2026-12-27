from copy import deepcopy

class Question:
    """Methods that are related to calculating scores on a form

    Public Methods:
    __init__(self, *args),
    make_dict(opt),
    set_weight(self, weighted, weight),
    set_score(self,answer),
    debug_dummy_object(),
    fetch_weighted_list(obj),
    sum(*args),
    subtract(obj1, obj2),
    __add__(self,other),
    __sub__(self,other)
    """

    def __init__(self, *args):
        """Initialize a new Question object.
        
        Keyword arguments:
        self -- reference to the instance
        args -- must contain an ordered iterable with 5 string elements inside of it
        """
        self.weighted = args
        self.question = ""

    @staticmethod
    def make_dict(opt):
        return {
            "option": opt,
            "score": 0,
            "weight": 0,
        }

    @property
    def weighted(self):
        """ for self.weighted."""
        return self._weighted

    @weighted.setter
    def weighted(self, options):
        weighted_list = []
        if len(options) == 1 and type(options[0]) == list:
            options = options[0]
        for option in options:
            if isinstance(option, str):
                weighted_list.append(self.make_dict(option))
            else:
                raise TypeError(f"Element not a string, nor a list got {type(option)} instead")

        if len(weighted_list) != 5:
            raise ValueError(
                f"Not enough arguments for instance attribute score. Needed 5, got{len(weighted_list)}"
            )

        self._weighted = weighted_list

    def set_weight(self, weighted, weight):
        if type(weighted) != str:
            raise TypeError(f"weighted is not a str, got {type(weighted)} instead")
        if type(weight) != int and type(weight) != float:
            raise TypeError(
                f"weight must be an int OR a float. Got {type(weight)} instead"
            )

        for options in self.weighted:
            if weighted == options["option"]:
                options["weight"] = weight

    def set_score(self, answer):
        if type(answer) != int:
            raise ValueError("Answer must be an interger!")

        if answer not in (1, 2, 3, 4, 5):
            raise ValueError(
                f"Answer not in range of one to five(got {answer} instead)"
            )

        for element in self.weighted:
            if element["weight"] != 0:
                if element["weight"] > 0:
                    element["score"] = element["weight"] - (answer - 1)
                elif element["weight"] < 0:
                    element["score"] = element["weight"] + (answer - 1)

    @staticmethod
    def debug_dummy_object():
        question1 = Question("a", "b", "c", "d", "e")
        question1.set_weight("a", 2)
        question1.set_weight("e", -1)
        return question1

    @staticmethod
    def fetch_weighted_list(obj):
        weighted_list = []
        for weighted in obj.weighted:
            weighted_list.append(weighted["option"])
        return weighted_list

    @staticmethod
    def sum(*args):
        if len(args) == 1 and isinstance(args[0], list):
            sum_arg = deepcopy(args[0][0])
            arg_list = args[0][1:]
        else:
            sum_arg = args[0]
            arg_list = args[1:]
        
        for arg_object in arg_list:
            for idx, ele in enumerate(arg_object.weighted):
                sum_arg.weighted[idx]["score"] += ele["score"]

        return sum_arg

    @staticmethod
    def subtract(obj1, obj2):
        subtracted_obj = deepcopy(obj1)
        for idx, weighteds in enumerate(subtracted_obj.weighted):
            print(weighteds)
            weighteds["score"] -= obj2.weighted[idx]["score"]

        return subtracted_obj

    def __add__(self, other):
        return self.sum(self,other)

    def __sub__(self,other):
        return self.subtract(self,other)
        

            
