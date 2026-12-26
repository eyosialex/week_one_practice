from model import student_object
#variable
name="eyosi"
age=20
department="computer science"
grade=3.5
print("My name is", name)
print("I am", age, "years old")
print     ("I am studying in the", department, "department")
#conditional statement
if (grade>=3.0):
    print("I have passed the course"
     )
else:
    print("I have failed the course")
#list
students=["eyosi", "john", "mary", "jane"]
print("The students in the class are:", students)
for student in students:
    print(student)
#dictionary
student_info={"name": "eyosi",
               "age": 20, 
               "department": "computer science",
               "grade": 3.5
               }
print("The student's information is:", student_info)
print("The student's name is:", student_info["name"])
print("The student's age is:", student_info["age"])
print("The student's department is:", student_info["department"])
print("The student's grade is:", student_info["grade"])     
#dictionary with list
student_collection=[
    {
               "name": "eyosi",
               "age": 20, 
               "department": "computer science",
               "grade": 3.5

    },
     {
                   "name": "fira",
                   "age": 54, 
                   "department": "computer science",
                   "grade": 3.0
    
        }
]
for student in student_collection:
    print("The student's information is:", student)
    print("The student's name is:", student["name"])
    print("The student's age is:", student["age"])
    print("The student's department is:", student["department"])
    print("The student's grade is:", student["grade"])
def display(student):
    print("The student's information is:")
    print("The student's name is:", student["name"])
    print("The student's age is:", student["age"])
    print("The student's department is:", student["department"])
    print("The student's grade is:", student["grade"])
for student in student_collection:
    display(student)

    student_collections=[
       student_object('eyosi', 20, 'computer science', 3.5),
       student_object('fira', 54, 'computer science', 3.0),
       student_object('john', 22, 'computer science', 2.5),
       student_object('mary', 21, 'computer science', 3.8),

    ]
    print("The students in the class are:")
    for student in student_collections:
        student.display()
    print("Checking if the students have passed the course:")
    for student in student_collections:
        student.check_pass()