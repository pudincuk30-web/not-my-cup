import pytest
from questions import Question

def test_correct_initialization():
    question1 = Question("wt", "gt", "yt", "ot", "bt")
    assert question1.scores == {"wt": 0, "gt": 0, "yt" : 0, "ot" : 0, "bt" : 0}

def test_insufficient_options():
    with pytest.raises(ValueError):
        question1 = Question("wt")

def test_too_much_options():
    with pytest.raises(TypeError):
        question1 = Question("wt", "ge", "yt", "ot", "bt", "puerht")
