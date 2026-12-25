import pytest
from questions import Question

def make_correct_structure(*args):
    arg_list = []
    for option in args:
        arg_list.append({"option": option, "score": 0, "weight" : 0})
    return arg_list

def test_correct_initialization():
    question1 = Question("a", "b", "c", "d", "e")
    correct_structure = make_correct_structure("a", "b", "c", "d", "e")
    assert question1.weighted == correct_structure

def test_insufficient_options():
    with pytest.raises(ValueError):
        Question("wt")

def test_too_much_options():
    with pytest.raises(ValueError):
        Question("wt", "ge", "yt", "ot", "bt", "puerht")

