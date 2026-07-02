
class first:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def showvalue(self):
        print(self.name)
        print(self.roll)

class second:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def showvalue(self):
        print(self.name)
        print(self.roll)

class third:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def showvalue(self):
        print(self.name)
        print(self.roll)



ob1=first("max",45)
ob2=second("martin",23)
ob3=third("sharma",50)
for x in (ob1,ob2,ob3):
    x.showvalue()


class brand:
    def __init__(self,name,publicity):
        self.name=name
        self.publicity=publicity
    def showbrand(self):
        print(self.name)
        print(self.publicity)

class first:
    def __init__(self,name,publicity):
        self.name=name
        self.publicity=publicity
    def showbrand(self):
        print(self.name)
        print(self.publicity)
    
class second:
    def __init__(self,name,publicity):
        self.name=name
        self.publicity=publicity
    def showbrand(self):
        print(self.name)
        print(self.publicity)


ob1=brand("adidas",990)
ob2=first("calvin kelin",810)
ob3=second("puma",720)
for  x in (ob1,ob2,ob3):
      x.showbrand()




class cars:
    def __init__(self,name,model):
        self.name=name
        self.model=model
    def showdata(self):
        print(self.name)
        print(self.model)

class second:
    def __init__(self,name,model):
        self.name=name
        self.model=model
    def showdata(self):
        print(self.name)
        print(self.model)

class third:
    def __init__(self,name,model):
        self.name=name
        self.model=model
    def showdata(self):
        print(self.name)
        print(self.model)

ob1=cars("oddi",2024)
ob2=second("defender",2025)
ob3=third("GT mustang",2004)
for x in (ob1,ob2,ob3):
    x.showdata()



"""class Grand_vitara:
    def __init__(self,name,number):
        self.name=name
        self.number=number
    def showdata(self):
        print(self.name)
        print(self.number)

class Grand_father:
    def __init__(self,name,number):
        self.name=name
        self.number=number
    def showdata(self):
        print(self.name)
        print(self.number)

class Grand_mother:
    def __init__(self,name,number):
        self.name=name
        self.number=number
    def showdata(self):
        print(self.name)
        print(self.number)

ob1=Grand_vitara("jimmny",9990)
ob2=Grand_father("Alto",8808)
ob3=Grand_mother("Nano",2203)
for x in (ob1,ob2,ob3):
    x.showdata()"""



