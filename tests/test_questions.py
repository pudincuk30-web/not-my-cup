import pytest
from questions import Question
from copy import deepcopy
def make_correct_structure(*args):
    arg_list = []
    for option in args:
        arg_list.append({"option": option, "score": 0, "weight" : 0})
    return arg_list

def test_correct_initialization():
    question1 = Question("a", "b", "c", "d", "e")
    correct_structure = make_correct_structure("a", "b", "c", "d", "e")
    assert question1.weighted == correct_structure

def test_list_initialization():
    question1 = Question(["a","b","c","d","e"])
    correct_structure = make_correct_structure("a", "b", "c", "d", "e")
    assert question1.weighted == correct_structure

def test_list_int_initialization():
    with pytest.raises(TypeError):
        Question([1,2,3,4,5])

def test_list_insufficient_initialization():
    with pytest.raises(ValueError):
        Question(["a"])

def test_insufficient_options():
    with pytest.raises(ValueError):
        Question("wt")

def test_too_much_options():
    with pytest.raises(ValueError):
        Question("wt", "ge", "yt", "ot", "bt", "puerht")

def test_positive_weight_assign():
    question1 = Question("a", "b", "c", "d", "e")
    question1.set_weight("a", 2)
    assert question1.weighted[0] == {"option" : "a","score" : 0, "weight" : 2,}

def test_negative_weight_assign():
    question1 = Question("a", "b", "c", "d", "e")
    question1.set_weight("a", -2)
    assert question1.weighted[0] == {"option" : "a","score" : 0, "weight" : -2,}

def test_float_weight_assign():
    question1 = Question("a", "b", "c", "d", "e")
    question1.set_weight("a", -2.5)
    assert question1.weighted[0] == {"option" : "a","score" : 0, "weight" : -2.5,}
    question1.set_weight("a", 2.5)
    assert question1.weighted[0] == {"option" : "a", "score" : 0, "weight" :2.5,}        

def test_str_weight_assign():
    question1 = Question("a", "b", "c", "d", "e")    
    with pytest.raises(TypeError):
        question1.set_weight("a", "ok")


def test_score_set_int_4():
    question1 = Question.debug_dummy_object()
    question1.set_score(4)
    assert question1.weighted[0]["score"] == -1
    assert question1.weighted[4]["score"] == 2

def test_score_set_int_1():
    question1 = Question.debug_dummy_object()
    question1.set_score(1)
    assert question1.weighted[0]["score"] == 2
    assert question1.weighted[4]["score"] == -1

def test_score_set_float():
    question1 = Question.debug_dummy_object()
    with pytest.raises(ValueError):
        question1.set_score(2.5)

def test_score_set_str():
    question1 = Question.debug_dummy_object()
    with pytest.raises(ValueError):
        question1.set_score("2")

def test_score_set_out_of_range():
    question1 = Question.debug_dummy_object()
    with pytest.raises(ValueError):
        question1.set_score(0)
        question1.set_score(6)

def test_copy_options():
    question1 = Question.debug_dummy_object()
    assert Question.fetch_weighted_list(question1) == ["a", "b", "c", "d", "e"]



def test_sum_instances():
    q1 = Question.debug_dummy_object()
    q2 = Question.debug_dummy_object()
    q1.set_score(3)
    q2.set_score(5)
    sum_tester = deepcopy(q1)
    newsum = Question.sum(q1,q2)
    sum_tester.weighted[0]["score"] += q2.weighted[0]["score"]
    sum_tester.weighted[-1]["score"] += q2.weighted[4]["score"]
    assert sum_tester.weighted == newsum.weighted

def test_sum_list():
    q1 = Question.debug_dummy_object()
    q2 = Question.debug_dummy_object()
    q1.set_score(3)
    q2.set_score(5)
    q_list = [q1,q2]
    sum_tester = deepcopy(q1)
    newsum = Question.sum(q_list)
    sum_tester.weighted[0]["score"] += q2.weighted[0]["score"]
    sum_tester.weighted[-1]["score"] += q2.weighted[-1]["score"]
    assert sum_tester.weighted == newsum.weighted

def test_subtract():
    q1 = Question.debug_dummy_object()
    q2 = Question.debug_dummy_object()
    q1.set_score(3)
    q2.set_score(5)
    subtr_tester = deepcopy(q1)
    subtr_q =Question.subtract(q1,q2)
    subtr_tester.weighted[0]["score"] -= q2.weighted[0]["score"]
    subtr_tester.weighted[-1]["score"] -= q2.weighted[-1]["score"]
    assert subtr_q.weighted == subtr_tester.weighted

def test_overload_add():
    q1 = Question.debug_dummy_object()
    q2 = Question.debug_dummy_object()
    q1.set_score(3)
    q2.set_score(5)
    sum = q1 + q2
    assert Question.sum(q1,q2).weighted == sum.weighted

def test_overload_sub():
    q1 = Question.debug_dummy_object()
    q2 = Question.debug_dummy_object()
    q1.set_score(3)
    q2.set_score(5)
    sub = q1 - q2
    assert Question.subtract(q1,q2).weighted == sub.weighted

