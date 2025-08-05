# class Person:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def say_hello(self):
#         print(self.name, self.age)

# p1 = Person("ram", 25)
# p1.say_hello()

# p2 = Person("raj",22)
# p2.say_hello()
# print(p2.name)


class Student:
    def __init__(self, name):
        self.name = name  

    def get_name(self):
        print("Getting name")
        return self.name

    def set_name(self, value):
        print("Setting name")
        self.name = value

    def calling(self):
        # print(self.name)
        return self.name


s = Student("rajj")
print(s.get_name())   

s.set_name("kumar")       
print(s.get_name())     

s1= Student("RAJ")   
print(s1.calling())

print(s.get_name())  
print(s.name)


