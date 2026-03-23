import copy


class Person:
    def __init__(self, name):
        self.name = name

    def set_name(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def print_name(self):
        print('name of the person:', self.name)

person1 = Person(" ")
person2 = Person(" ")
person1.set_name("Alice")
person1.print_name()
person2 = person1  #shallow copy
person2.print_name()
person2.get_name()

person2.set_name("Bob")
person1.get_name()
person2.print_name()

person3 = Person(" ")
person4 = Person(" ")
person3.set_name("Charlie")
person3.print_name()

person4 = copy.deepcopy(person3)  #deepcopy
person4.get_name()
person4.print_name()

person4.set_name("David")
person3.get_name()
person4.print_name()