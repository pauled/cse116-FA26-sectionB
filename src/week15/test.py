class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def ageYear(self):
        self.age+=1
    def __str__(self):
        out=self.name+": "+str(self.age)
        return out
class University:
    def __init__(self,name):
        self.name=name
    def __str__(self):
        return self.name
class Student(Person,University):
    def __init__(self, name, age,gpa,school):
        self.gpa=gpa
        Person.__init__(self,name,age)
        University.__init__(self,school)
    def __str__(self):
        out=Person.__str__(self)
        out+=University.__str__(self)+" gpa: "+str(self.gpa)
        return out

p1 = Person("Emil", 36)

print(p1.name)
print(p1.age)
p1.ageYear()
print(p1.age)
print(p1)
s1=Student("Abby",21,4.0,"UB")
print(s1)
print(s1.age)
print(s1.name)