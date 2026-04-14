class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        x=self.a+self.b
        print('sum:',x)
    def sub(self):
        x=self.a-self.b
        print('diff:',x)
    def mul(self):
        x=self.a*self.b
        print('multiply:',x)
    def div(self):
        x=self.a/self.b
        print('Division:',x)
c=calculator(67,67)
c.add()
c.sub()
c.mul()
c.div()
