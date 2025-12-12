#Activity 1

class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name= name
        self.max_speed= max_speed
        self.mileage = mileage
class Bus(Vehicle):
    pass

School_bus=Bus("School Volvo", 180, 12)
print("Vehicle Name:", School_bus.name, "\nSpeed :", School_bus.max_speed,
      "\nMileage :", School_bus.mileage)

#Activity 2

class Person(object):
    def __init__(self, name, idnumber):
        self.name= name
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)
class Employee(Person):
    def __init__(self, name, idnumber, salary, post):
        self.salary= salary
        self.post= post
        Person.__init__(self, name, idnumber)
a = Employee('Rahul', 880216, 20000, "Intern")
a.display()