def sum_digits(number):
    result = 0
    for char in str(number):
        if char =="." or char=="-":
          result = result
        else:
          result += int(char) 

    return result


def test_one_digit_number():
    assert sum_digits(5) == 5

def test_input_of_zero():
    assert sum_digits(0)==0

def test_mutipl_numbers():
    assert sum_digits(23)== 5
    assert sum_digits(5746) == 22

def test_floats_numbers():
    assert sum_digits(23.6) == 11
    assert sum_digits(5.13) == 9

def test_negative_number():
    assert sum_digits(-123)==6


 
