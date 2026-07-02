class eight:
    def showvalue(self):
        print("it is inside the eight class")

class nine(eight):
    def ninevalue(self):
        print("it is inside the nine class")

class ten(eight):
    def tenvalue(self):
        print("it is inside the ten class")

ob1=eight()
ob2=nine()
ob3=ten()
ob2.showvalue()
ob3.showvalue()
