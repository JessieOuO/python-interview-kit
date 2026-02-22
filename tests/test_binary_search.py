from binary_search import binary_search

def test_binary_search_found():
    assert binary_search([1,2,3,4,5], 4) == 3

def test_binary_search_not_found():
    assert binary_search([1,2,3], 99) == -1
