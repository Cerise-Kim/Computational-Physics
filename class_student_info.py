class Student:
    def __init__(self, name, age, location):
        self.name = name
        self.age = age
        self.location = location

    def __str__(self):
        return "Name: {0}, Age: {1}, Location: {2}".format(self.name, self.age, self.location)

student1 = Student("Alice", 20, "Edinburgh")
student2 = Student("Bob", 22, "Glasgow")
student3 = Student("Charlie", 21, "Aberdeen")

