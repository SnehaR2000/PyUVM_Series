class NumberManipulator:
    data_member = 10

    def __init__(self, data_member):
        self.data_member = data_member


    def set_datam(self,data_member):
        self.data_member = data_member

    def get_sqdatam(self):
        return self.data_member ** 2




n1 = NumberManipulator(10)
print('data_member:',n1.data_member)

n1.set_datam(45)
print('data_member:',n1.get_sqdatam())
