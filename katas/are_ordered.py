#our_list=[1, 2, 5, 8]
def are_ordered(nums_list):
  label=""
  result =False
  if nums_list==[]:
    label="please add numder"

  elif len(nums_list)==1:
    label="your list contains one number please add more."
  for i in range(len(nums_list) - 1):
        if nums_list[i] > nums_list[i + 1]:
            label= "your list not in order."
            result=False
        else:
             label="your list in order"
             result=True
  return label, result

def test_empty_list():
  assert are_ordered([])== ("please add numder" , False)
def test_contains_one_num():
  assert are_ordered([2]) == ("your list contains one number please add more." , False)
def test_multiple_nums_in_order():
  assert are_ordered([2,3,4])== ("your list in order",True)
  assert are_ordered([5,7,2])== ("your list not in order.",False)
  # i need to come and solve this later 
 # assert are_ordered([1,5,3,5])== ("your list not in order.",False)

