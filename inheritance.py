"""class academy:
    def __init__(self,num):
        self.num=num
        pass
    def mydata(self):
        print("this is academy method",num)
        

class eight(academy):
    def yourdata():
        print("this is your academy method")



ob=academy(5)
ob1=eight()

ob1.mydata()"""
 

"""class doubt:
    def __init__(self,num):
       self.num=num
       pass
    def mydoubt(self):
       print("this is my doubt",num)"""




class Grandparent:
    def method_a(self):
        print("Grandparent method")

class Parent(Grandparent): 
    def method_b(self):
        print("grandparent method")

class Child(Parent):       
    def method_c(self):
        print("Child method")


obj = Child()
obj.method_a() 
obj.method_b() 
obj.method_c()


class superclass:
    def super_method(self):
        print("super class method called")


class derivedclass1(superclass):
    def derived1_method(self):
        print("derived class1 method is called")

class derivedclass2(derivedclass1):
    def derived2_method(self):
        print("derived class2 is called")



d2=derivedclass2()

d2.super_method()
d2.derived1_method()
d2.derived2_method()
