class Question:
    def __init__(self, *args):
        self.weighted = args
        self.question = ""

    @staticmethod
    def make_dict(opt):
        return {"option" : opt,
                "score" : 0,
                "weight" : 0,
                }

    @property
    def weighted(self):
        return self._score

    @weighted.setter
    def weighted(self,options):
        score_list = []
        for option in options:
            if isinstance(option, str):
                score_list.append(self.make_dict(option))
            else:
                raise TypeError(f"Element not a string, got {type(option)} instead")
                
        if len(score_list) != 5:
            raise ValueError(f"Not enough arguments for instance attribute score. Needed 5, got{len(score_list)}")

        self._score = score_list

    def set_weight(self, weighted, weight):
        if type(weighted) != str:
            raise TypeError(f"weighted is not a str, got {type(weighted)} instead")
        if type(weight) != int and type(weight) != float:
            raise TypeError(f"weight must be an int OR a float. Got {type(weight)} instead")
        
        for options in self.weighted:
            if weighted == options["option"]:
                print("found")
                options["weight"] = weight


        

        