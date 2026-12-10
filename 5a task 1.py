class Student:
    def greet(self):
        print("Hello from", self.name)


student = Student()
student.name = "manu"
student.age = 20
print(student.name, student.age)
student.greet()