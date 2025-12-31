class student:
    name="ranjana Thapa"
s1=student()
print(s1.name)

class car:
    color="red"
    brand="mercedes"
s1=car()
print(s1.color)


# constractor
class student:
    college="phoenix college of management"
    def __init__(self,fullname):
     self.name=fullname
s1=student("ranjana")
print(s1.name)
print(student.college)

class student():
 def __init__(self,fullname):
    self.name=fullname
 def hello(self):
    print("hello",self.name)
s1=student("diwash")
s1.hello()


