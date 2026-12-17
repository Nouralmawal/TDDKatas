

def sum_args(*val):
    total=0
    for num in val:
        total+=num
    return total


def test_no_arg():
    assert sum_args()==0
def test_one_arg():
    assert sum_args(9)==9
def test_multiple_args():
    assert sum_args(6,9,0,7,3)==25
