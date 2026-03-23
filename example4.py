#### Design Code ####
#module mul(
#    input[15:0] a, b,
#    input rst, clk,
#    output[31:0] y,
#    output done);
#endmodule

class Transaction:

    def __init__(self, a=10,b=15, rst=0, clk=0, y= None, done=False):
        self.a = a
        self.b = b
        self.rst = rst
        self.clk = clk
        self.y = self.b * self.a if y is None else y
        self.done = done


    def set_a(self,a):
        self.a = a

    def get_a(self):
        return self.a

    def set_b(self,b):
        self.b = b

    def get_b(self):
        return self.b

    def set_rst(self,rst):
        self.rst = rst

    def get_rst(self):
        return self.rst

    def set_clk(self,clk):
        self.clk = clk

    def get_clk(self):
        return self.clk

    def set_y(self,y):
        self.y = y

    def get_y(self):
        return self.y

    def set_done(self,done):
        self.done = done

    def get_done(self):
        return self.done


t1 = Transaction(17,15,0,0,done=False)
print('a:',t1.a, 'b:',t1.b, ' rst:',t1.rst, 'clk:',t1.clk, 'y:',t1.y, ' done:',t1.done)


