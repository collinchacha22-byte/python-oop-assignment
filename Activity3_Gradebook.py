class Student:
    def __init__(self,name,score):
        self.name=name 
        self.score=score
class Gradebook:
    def __init__(self):
        self.students=[]
    def add_student(self,student):
        self.students.append(student)
    def get_avarage(self):
        if len(self.students) == 0:
            return 0
        total = 0
        for student in self.students:
            total+=student.score
        return total / len(self.students)
s1=Student("collin",95)
s2=Student("mwita",90)
s3=Student("chacha",80)
s4=Student("bezzos",100)

gradebook1=Gradebook()
gradebook1.add_student(s1)
gradebook1.add_student(s2)
gradebook1.add_student(s3)
gradebook1.add_student(s4)

print("class avarage" , gradebook1.get_avarage())