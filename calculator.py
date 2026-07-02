class six:
    x=90
    def __init__(cafe,name,password):
         cafe.name=name
         cafe.password=password


    def first(cafe):
        y=10
        print("this is cafe's name")
        print(y)
        print(cafe.name)
        print(cafe.password)


    def second(cafe):
        print("this is second cafe's name")
        print(cafe.name)
        print(cafe.password)


ob=six("snapi cafe",999)
obj=six("honey cafe",888)
print(ob.x)
ob.first()
obj.second()
