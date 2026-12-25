class Question:
    def __init__(self, option1,option2,option3,option4,option5):
        self.scores = {option1 : 0,
                      option2: 0,
                      option3 : 0,
                      option4: 0,
                      option5 : 0
                      }
        self.question = ""

        @property
        def score(self):
            return self._scores

        @score.setter
        def scores(self):
            if isinstance(self.scores, dict):
                raise TypeError("Inputted options is not a dictionary")

        