class Student:
    def greet(self):
        print("Hello from", self.name)


student = Student()
student.name = "krishna"
student.age = 20
print(student.name, student.age)
student.greet()