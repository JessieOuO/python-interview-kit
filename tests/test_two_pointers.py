from two_pointers import two_sum

def test_two_sum_basic():
    assert two_sum([1,2,3,4,6], 7) == [0,4]

def test_two_sum_none():
    assert two_sum([1,2,3], 100) is None
