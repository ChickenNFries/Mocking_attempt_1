from unittest.mock import Mock
from lib.coach import Coach

def test_coach_adds_student():
    coach = Coach("Alice")

    mock_student = Mock()
    
    coach.add_student(mock_student)
    assert mock_student in coach.students

def test_can_print_student_names():
    coach = Coach("Bob")

    student = Mock()
    student.name = "John"

    student2 = Mock()
    student2.name = "Paul"

    student3 = Mock()
    student3.name = "George"

    student4 = Mock()
    student4.name = "Ringo"

    coach.add_student(student)
    coach.add_student(student2)
    coach.add_student(student3)
    coach.add_student(student4)

    assert coach.print_student_names() == "John, Paul, George, Ringo"

def test_coach_can_count_submissions():
    # 1. Setup: Create the Coach and some "fake" students
    coach = Coach("Alice")

    student = Mock()
    student.name = "Tina"
    student.count_submissions.return_value = 2

    student2 = Mock()
    student2.name = "Rose"
    student2.count_submissions.return_value = 3

    student3 = Mock()
    student3.name = "Janet"
    student3.count_submissions.return_value = 0

    student4 = Mock()
    student4.name = "Cloud"
    student4.count_submissions.return_value = 2

    coach.add_student(student)
    coach.add_student(student2)
    coach.add_student(student3)
    coach.add_student(student4)

    # Create students
    # Set count_submissions return value
    # Assign students to coach
    # Count coach submissions
    # Assert that submissions for each student tallys given number

    result = coach.count_submissions()

    assert result == 7