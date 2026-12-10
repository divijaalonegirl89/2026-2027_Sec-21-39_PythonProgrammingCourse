class Person:
   def _init_(self,name):
       self.name = name 
def show(self):
    print("Name:", self.name)
class Student(person):
    def _init_ (self, name, course):
        Person._init_(self, name) #or super()._init_(name)
        self.course = course
    def show_course(self):
        print("course:", self.course)

s = student("divija", "cyber")    
