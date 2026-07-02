 class eight:
     def showvalue(self):
         print("this is inside eight class")

 class academy(eight):
     def showvalue(self):
         print("this is inside academy class")

  class computer(eight):
      def showvalue(self):
         print("this is inside the computer class")

 a=eight()
 b=academy()
 c=computer()
 a.showvalue()
 b.showvalue()
 c.showvalue()


class first():
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def myvalue(self):
        print("this is first class")

class newclass(first):
    pass

class second(first):
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll

    def myvalue(self):
        print("this is second class")

class third(first):
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def myvalue(self):
        print("this is third class")


a=first("max",56)
new=newclass("max",56)
b=second("martin",76)
c=third("alex",83)

new.myvalue()

for x in (a,b,c):
    print(x.name)
    print(x.roll)
    x.myvalue()

##
class mine:
    def showdata(self):
        print("this is mine class")

class first(mine):
    def showdata(self):
        print("this is inside first class")

class second(mine):
    def showdata(self):
        print("this is inside second class")

class third(mine):
    def showdata(self):
        print("this is inside fourth class")


a=mine()
b=first()
c=second()
d=third()


a.showdata()
b.showdata()
c.showdata()
d.showdata()

##
class Vande_Bharat:
    def __init__(self,name,box):
        self.name=name
        self.box=box
    def showvalue(self):
        print("this is vande bharat box 1")

class AVDH(Vande_Bharat):
    pass

class hamsafar:
    def __init__(self,name,box):
        self.name=name
        self.box=box
    def showvalue(self):
        print("this is hamsafar box 9")

class Vaishali:
    def __init__(self,name,box):
        self.name=name
        self.box=box
    def showvalue(self):
        print("this is Vaishali box 2(SL)")

class Bombay_express:
    def __init__(self,name,box):
        self.name=name
        self.box=box
    def showvalue(self):
        print("this is Bombay express box 3(SL)")


A=Vande_Bharat("Vijay",2)
new=AVDH("vijay",2)
B=hamsafar("Aman",9)
C=Vaishali("Naman",6)
D=Bombay_express("Raju",1)

new.showvalue()

for x in (A,B,C,D):
    print(x.name)
    print(x.box)
    x.showvalue()


"""K=10
while K<20:
    K+=5
    print(K)

C=str(input("enter your character:"))
List_v=["a","e","i","o","u"]
if C in range List_v:
    print(C,"is a vowel")
else:
    print(c,"is a constant")


print("1. area of circle")
print("2.circumference of circle")
choice=int(input("enter choice(1/2):"))
if choice==1:
     r=float(input("enter radius:"))
     area=(22/7)*r*r
     print("Area of circle is :",area)
elif choice==2:
    r=float(input("enter radius:"))
    circumference=2*(22/7)*r
    print("circumference of circle is :",circumference)


a=1
while a<=1000:
    if a%2!=0:
        print(a)
        a+=1

num1=int(input("enter ur first no.:"))
num2=int(input("enter ur second no.:"))
num3=int(input("enter ur third no.:"))
if ((num1%3==0 or num1%5==0)and
    (num2%3==0 or num2%5==0)and
    (num3%3==0 or num3%5==0)):
    print("ok")
else:
    print("not ok")"""





                 


