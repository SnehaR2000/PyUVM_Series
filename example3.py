class StringManipulator:


    def __init__(self,value):
        self.value = ""

    def set_string(self,value):
        self.value = value

    def get_string_length(self):
        return len(self.value)

s1 = StringManipulator("")
s1.set_string("Hello, World!")
result = s1.get_string_length()
print('length of string is :',result)

