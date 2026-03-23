class parent:
    a = 0

    def set_a(self, a):
        self.a = a

    def get_a(self):
        return self.a

    def print_a(self):
        print('value of a:', self.a)


p1 = parent()
p1.set_a(45)
p1.print_a()


class child(parent):
    c = 0

    def set_c(self, c):
        self.c = c

    def get_c(self):
        return self.c


c1 = child()
c1.set_a(34)
c1.print_a()
c1.set_c(56)
print('c:', c1.get_c())
