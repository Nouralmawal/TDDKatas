def check_students(students, cohort):
     for student in students:
        if student['cohort'] != cohort:
            return False

     return True



def test_one_student_list():
    students = [{"name": "Ben", "cohort": "October"}]

    assert check_students(students, "October") == True
    assert check_students(students, "April") == False

def test_two_students_list():
    students = [{"name": "Ben", "cohort": "June"}, {"name": "Tony", "cohort": "October"}]

    assert check_students(students, "June") == False
    assert check_students(students,"October")==False
def test_many_students_list():
    students = [{"name": "Ben", "cohort": "June"}, {"name": "Tony", "cohort": "October"},{"name": "Ben", "cohort": "April"}]

    assert check_students(students, "June") == False
    assert check_students(students,"October")==False
    assert check_students([{"name": "Ben", "cohort": "April"}, {"name": "Tony", "cohort": "April"},{"name": "Ben", "cohort": "April"}],"April")==True



