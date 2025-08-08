class Student:
    def __init__(self,student_name,id,current_class):
        self.name=student_name
        self.id=id
        self.current_class=current_class
    def __repr__(self) -> str:
        return f"Student with name: {self.name}, class: {self.current_class}, id: {self.id}"
class Teacher:
    def __init__(self,name,subject,id):
        self.name=name
        self.subject=subject
        self.id=id
    def __repr__(self) -> str:
        return f"Teacher name: {self.name}, subject: {self.subject}"
class School:
    def __init__(self,name):
        self.name=name
        self.teacher=[]
        self.student=[]
    def add_teacher(self,name,subject):
        id=len(self.teacher)+100
        techer=Teacher(name,subject,id)
        self.teacher.append(techer)
    def add_studenr(self,name,fee):
        if fee<6500:
            print(f"Not enough money {name}")
        else:
            id=len(self.student)+1
            student=Student(name,id,1)
            self.student.append(student)
            print(f'{name} well come to our school')
    def __repr__(self) -> str:
        print("out students")
        for student in self.student:
            print(student)
        print("*****out techers*****")
        for teacher in self.teacher:
            print(teacher)
        return "all the best"


school=School("Jahed school and collage")
school.add_studenr("salmon",6500)
school.add_studenr("salina",5000)
school.add_studenr("kmina",8000)

school.add_teacher('karim',"algo")
school.add_teacher("salim","data")
print(school)