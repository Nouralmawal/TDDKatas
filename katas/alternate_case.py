def alternate_case(text):
    new_text=""
    new_list=[]
    if text!="":
     for i,letter in enumerate(text):
         if i%2!= 0:
             letter=letter.lower()
         elif i %2==0:
             letter =letter.upper()
         new_list.append(letter)#['a','n','l']
    new_text=''.join(new_list)


    return new_text

def test_empty_string():
    assert alternate_case("")== ""
def test_all_cap_letters_already():
   assert alternate_case("HVJVHMV")=="HvJvHmV"
#def test_one_lower_letter_to_cap():
    #assert alternate_case("t")=="T"
#def test_first_letter_to_cap():
    #assert alternate_case("hello")=="Hello"
def test_alternates_between_upper__lower():
    assert alternate_case("hello")=="HeLlO"
    assert alternate_case("faILeD")=="FaIlEd"



    