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
        self -- reference to the instance |
        args -- must contain an ordered iterable with 5 string elements inside of it
        """
        self.weighted = args
        self.question = ""

    @staticmethod
    def make_dict(opt):
        """Transform opt into a dictionary.

        Keyword Argument:

        opt -- option from weighted property

        Return a dictionary:

        {
        "option": opt,
        "score": 0,
        "weight": 0,
        }
        """

        return {
            "option": opt,
            "score": 0,
            "weight": 0,
        }

    @property
    def weighted(self):
        """return self.weighted."""

        return self._weighted

    @weighted.setter
    def weighted(self, options):
        """Transform options into dictionary
        
        Keyword Arguments:

        self -- reference to the instance |
        options -- value of self.weighted

        Side effects:

        Create a new weighted dictionary via make_dict

        Exceptions:

        TypeError -- raise when an element inside options is not a string |
        ValueError -- raise when the length of options is not five
        """

        weighted_list = []
        print(len(options))
        if len(options) == 1:
            options = options[0]
            if isinstance(options,list):
                print("this is a list")
            elif isinstance(options, dict):
                print("this is a dict")
        if isinstance(options, dict):
            print("this is a dict")
        else:
            print("this is not a dict")
            for option in options:
                # this still runs regardless if it's a dict or a list
                # make it not run if it is a dict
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
        """Set weight of an option inside weighted.

        Keyword Arguments:

        self -- reference to instance |
        weighted -- an option user would like to change str |
        weight -- weight of said option, decrement later if score is higher than one

        Side Effects:
        
        Change the weight value of weighted to weight.

        Exceptions:

        TypeError -- raise when weighted is not a str |
        TypeError -- raise when weight is not an int nor a float
        """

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
        """Set the score for the entire instance

        Keyword Arguments:
        self -- reference to self |
        answer -- answer from the question, range from one to five

        Side Effects:
        Increment/Decrement the score of each option depending on how high answer is.
        Calculate change by checking if weight is a positive or negative number. 
        If positive, decrement score by weight - (answer - 1).
        If negative, increment score by weight + (answer - 1).
        If zero, skip it.

        Exceptions:
        ValueError -- Raise when answer is not an interger
        ValueError -- Raise when answer is not in the range of one to five

        """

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
        """Create dummy object for testing purposes.

        Return an instance with a-e as it's options, with 'a' having two weight and 'e' having -1 weight.
        """

        question1 = Question("a", "b", "c", "d", "e")
        question1.set_weight("a", 2)
        question1.set_weight("e", -1)
        return question1

    @staticmethod
    def fetch_weighted_list(obj):
        """Fetch a weighted list from an existing Question instance.

        Keyword Argument:
        obj -- an instance whom you will take the list from

        Return the weighted list of options only from the weighted attribute.
        """

        weighted_list = []
        for weighted in obj.weighted:
            weighted_list.append(weighted["option"])
        return weighted_list

    @staticmethod
    def sum(*args):
        """Sum up the scores of two or more instances of Question.

        Keyword Arguments:
        *args -- Take any amount of arguments. If only one is inside, check if it's a list.

        Return sum_arg which contains a question instance which has it's score values summed up. Does not sum in place.
        """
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
        """Subtract scores from two instances of Question.

        Key Arguments:
        obj1 -- the object which will be subtracted from
        obj2 -- the object that will subtract obj1 

        Return a new object with subtracted scores. Does not subtract in place.
        """
        subtracted_obj = deepcopy(obj1)
        for idx, weighteds in enumerate(subtracted_obj.weighted):
            print(weighteds)
            weighteds["score"] -= obj2.weighted[idx]["score"]

        return subtracted_obj

    def __add__(self, other):
        return self.sum(self,other)

    def __sub__(self,other):
        return self.subtract(self,other)
        

            
