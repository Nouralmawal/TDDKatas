

def nc_max (nums_list):
    max_num=0
    if nums_list == []:
        max_num= None
    elif len(nums_list)==1:
        max_num=nums_list[0]
    elif len(nums_list)>=2:    
       
        for number in nums_list:
            if number > max_num:
             max_num= number
        
    return max_num
def nc_min (nums_list):
    min_num=0
    if nums_list == []:
        min_num=None
    elif len(nums_list)==1:
            min_num=nums_list[0]

    return min_num


def test_empty_list():
   empty_list=[]
   assert nc_max(empty_list)==None
   assert nc_min(empty_list)==None

def test_list_of_one_number():
    assert nc_max([6])==6
    assert nc_min([9])==9

def test_list_of_mutiple_numbers():
    assert nc_max([5,68])==68

def test_list_of_neg_numbers():
    assert nc_max([2,5,-9])==5
def test_list_contains_dobule_numbers():
    assert nc_max([4,26,6.7])==26

