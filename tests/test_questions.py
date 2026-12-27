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

def test_copy_instance():
    question1 = Question.debug_dummy_object()
    question1.set_weight("a",2)
    question2 = Question.fetch_weighted_object(question1)
    assert question1.weighted == Question.fetch_weighted_object(question2).weighted


def test_sum_instances():
    q1 = Question.debug_dummy_object()
    q2 = Question.debug_dummy_object()
    q1.set_score(3)
    q2.set_score(5)
    sum = Question.sum(q1,q2)
    sum_tester = Question.fetch_weighted_object(q1)
    sum_tester.weighted[0]["score"] += q2.weighted[0]["score"]
    sum_tester.weighted[-1]["score"] += q2.weighted[4]["score"]
    assert sum_tester.weighted == sum.weighted

def test_sum_list():
    q1 = Question.debug_dummy_object()
    q2 = Question.debug_dummy_object()
    q1.set_score(3)
    q2.set_score(5)
    q_list = [q1,q2]
    sum = Question.sum(q_list)
    sum_tester = Question.fetch_weighted_object(q1)
    sum_tester.weighted[0]["score"] -= (3-1)
    sum_tester.weighted[-1]["score"] += (5 - 1)
    assert sum_tester.weighted == sum.weighted

# def test_subtract():
#     q1 = Question.debug_dummy_object()
#     q2 = Question.debug_dummy_object()
#     q1.set_score(3)
#     q2.set_score(5)
#     newscore = Question.subtract(q1,q2)
#     sum_tester = Question.debug_dummy_object()
#     sum_tester.weighted[0]["score"]