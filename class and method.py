"""class eightclass:
    myroll=""
    myid=""
    myname=""
    mydata=""
    def __init__(self):
        self.myroll
        self.myid
        self.myname
        self.mydata

    def showintro(self):
        print("Student Details")
        pass

    def inputdata(self):
        self.myname=input("enter your name")
        self.mydata=input("enter your data")
        self.myroll=input("enter roll no")
        self.myid=input("enter id no")
    def showdata(self):
        print("your name is",self.myname)
        print("your data is",self.mydata)
        print("your roll no is",self.myroll)
        print("your id is ",self.myid)

    

ob=eightclass()
ob.showintro()
ob.inputdata()
ob.showdata()"""



##
"""class eleventhclass:
    myclass="11th"
    mystutime=9
    myclasstime=5
    myroll=4

    def __init__(student):
        student.myclass
        student.mystutime
        student.myclasstime
        student.myroll
    
    def showintro(student):
        print("these are student details")
        pass
    def inputdata(student):
        student.myclass=input("enter your class")
        student.mystutime=input("enter your stutime")
        student.myclasstime=input("enter your classtime")
        student.myroll=input("enter your roll")

    def showdata(student):
        print("your class is",student.myclass)
        print("your stutime is ",student.mystutime)
        print("your class time is", student.myclasstime)
        print("your roll is ",student.myroll)


ob=eleventhclass()
ob.showintro()
ob.inputdata()
ob.showdata()"""



## Question
class numberclass:
    firstnumber="num"
    secondnumber="num2"

    def __init__(question):
        question.firstnumber
        question.secondnumber

    def intro(question):
        print("these are arithmetic's")
        pass
    
    def arithmetic(question):
        num=int(input("enter your first number"))
        num2=int(input("enter your second number"))
        print(num+num2)
        print(num-num2)
        print(num*num2)
        print(num/num2)

    def intro2(question):
        print("these are even or odd")
        pass
    
    def odd(question):
        num=int(input("enter your number"))
        if num%2==0:
            print("even number")
        else:
            print("odd number")
        num2=int(input("enter your second number"))
        if num2%2==0:
            print("even number")
        else:
            print("odd number")
    def intro3(question):
        print("these are prime or not prime")
        pass
    
    def prime(question):
        num=int(input("enter a number"))
        count=0
        for i in range(1,num+1):
            if num%i==0:
                count=count+1
            if count==1:
                print(num,"is a prime number")
            else:
                print(num,"is not a prime number")



ob=numberclass()
ob.intro()
ob.arithmetic()
ob.intro2()
ob.odd()
ob.intro3()
ob.prime()
