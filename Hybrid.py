class first:
    def firstvalue(self):
        print("this is first class")

class second(first):
    def secondvalue(self):
        print("this is second class")

class third(first):
    def thirdvalue(self):
        print("this is third class")

class forth(second,third):
    def forthvalue(self):
        print("this is third class")

###
ob1=first()
ob2=second()
ob3=third()
ob4=forth()
ob4.firstvalue()
ob4.thirdvalue()

class Eleventh:
    def midterm(self):
        print("This is my midterm")

class tenth(Eleventh):
    def preboard(Self):
        print("this is my preboard")

class twelveth(Eleventh):
    def board(self):
        print("this is my board")

class Graduation(tenth,twelveth):
    def Graduation(Self):
        print("this is my Graduation")

ob1=Eleventh()
ob2=tenth()
ob3=twelveth()
ob4=Graduation()
ob4.preboard()
ob4.board()

