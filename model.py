class student_object:
     def __init__(self, name, age, department, grade):
         self.name=name
         self.age=age
         self.department=department
         self.grade=grade
     def display(self):
         print("The student's information is:")
         print("The student's name is:", self.name)
         print("The student's age is:", self.age)
         print("The student's department is:", self.department)
         print("The student's grade is:", self.grade)
     def check_pass(self):
         if (self.grade>=3.0):
             print("I have passed the course")
         else:
             print("I have failed the course")