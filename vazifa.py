from abc import ABC, abstractmethod

class Exam(ABC):
    def __init__(self, student_name, exam_data):
        self.__student_name=student_name
        self.__exam_date=exam_data
        self.__score=0
    def set_score(self, score):
        if 0<=score<=100:
            self.__score=score
        else:
            raise ValueError("Ball 0-100 oralig'ida bo'lishi shart!")
    def get_score(self):
        return self.__score
    def get_student_name(self):
        return self.__student_name
    def get_exam_date(self):
        return self.__exam_date
    @abstractmethod
    def calculate_grade(self):
        pass

class MathExam(Exam):
    def __init__(self, student_name, exam_date, correct_answers, total_questions):
        super().__init__(student_name, exam_date)
        self.correct_answers=correct_answers
        self.total_questions=total_questions
        percent=(correct_answers/total_questions) * 100
        self.set_score(percent)
    def calculate_grade(self):
        s=self.get_score()
        if s>=90:return "A"
        if s>=80:return "B"
        if s>=70:return "C"
        if s>=60:return "D"
        return "F"

class PhysicsExam(Exam):
    def __init__(self, student_name, exam_date, lab_score, theory_score):
        super().__init__(student_name, exam_date)
        self.lab_score=lab_score
        self.theory_score=theory_score
        self.set_score(lab_score+theory_score)
    def calculate_grade(self):
        s=self.get_score()
        if s>=90: return 5
        if s>=75: return 4
        if s>=60: return 3
        return 2

class EnglishExam(Exam):
    def __init__(self, student_name, exam_date, reading, writing, speaking, listening):
        super().__init__(student_name, exam_date)
        avg = (reading+writing+speaking+listening)/4
        self.set_score(avg)
    def calculate_grade(self):
        s=self.get_score()
        if s>=85: return "A"
        if s>=70: return "B"
        if s>=55: return "C"
        return "F"