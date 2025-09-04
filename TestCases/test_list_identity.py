

from operations import get_list_ids

def test_get_list_ids():
    lst = [10, 20, 30, 40, 50]
    id1, id2, id3 = get_list_ids(lst)
    
    assert id1 == id2 == id3     # All must be same (aliasing)
