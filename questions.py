class Question:
    def __init__(self, *args):
        self.score = args
        self.question = ""

        @staticmethod
        def make_dict(opt):
            return {"option" : opt,
                    "score" : 0,
                    "weight" : 0,
                    }

        @property
        def score(self):
            return self._score

        @score.setter
        def score(self):
            score_list = []
            for option in self._score:
                if isinstance(option, str):
                    score_list.append(make_dict(option))
                else:
                    raise TypeError(f"Element not a string, got {type(option)} instead")
                
            if len(score_list) != 5:
                raise ValueError(f"Not enough arguments for instance attribute score. Needed 5, got{len(score_list)}")

            self._score = score_list


        

        