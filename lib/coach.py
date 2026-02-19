from lib.student import Student

class Coach:
    # User-facing properties:
    #   name: string
    #   students: list of instances of Student

    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        
    def count_submissions(self):
        return sum([student.count_submissions() for student in self.students])

    def print_student_names(self):
        return ", ".join([student.name for student in self.students])
    
    def upload_submission_for_students(self, submission):
        for student in self.students:
            student.add_submission(submission)