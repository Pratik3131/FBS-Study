import pickle

class Student:

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print(self.roll_no, self.name, self.marks)


# Creating Student Objects
s1 = Student(1, "Pratik", 85)
s2 = Student(2, "Rahul", 65)
s3 = Student(3, "Amit", 95)
s4 = Student(4, "Sanket", 75)

students = [s1, s2, s3, s4]


# Storing Objects in File
try:
    with open("student.dat", "wb") as f:
        pickle.dump(students, f)

    print("Student Records Stored Successfully")

except Exception as e:
    print(e)


# Reading Objects from File
try:
    with open("student.dat", "rb") as f:
        students = pickle.load(f)

    print("\nBefore Sorting:")
    for s in students:
        s.display()

    # Sorting Without Using sort()
    n = len(students)

    for i in range(n):
        for j in range(0, n - i - 1):

            if students[j].marks > students[j + 1].marks:
                students[j], students[j + 1] = students[j + 1], students[j]

    print("\nAfter Sorting According to Marks:")

    for s in students:
        s.display()

except Exception as e:
    print("Unexpected Error:", e)
