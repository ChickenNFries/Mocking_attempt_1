
class Student:
    # User-facing properties:
    #   name: string
    #   submissions: list of strings (submission names)

    def __init__(self, name):
        self.name = name
        self.submissions = []

    def add_submission(self, submission):
        self.submissions.append(submission)

    def count_submissions(self):
        return len(self.submissions)

