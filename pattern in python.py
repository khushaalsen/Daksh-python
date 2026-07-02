rows = int(input("Enter the row size for the pattern: "))
for i in range(1, rows + 1):  # Outer loop for rows
    for j in range(1, i + 1):  # Inner loop for columns
        print("*", end=" ")   # Print star
    print()

rows=int(input("enter the row size for the pattern:"))
for i in range(rows,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
        print()
## 2day
a=int(input("enter first side:"))
b=int(input("enter second side:"))
c=int(input("enter third side:"))
#calculate the semi-perimeter
s=(a+b+c)/2
#calculate the area
area=(s*(s-a)*(s-b)*(s-c))**0.5
print(area)


n=int(input("enter number of terms in sequence="))
for i in range (1,n+1):
    a=i*10*(-1)**i
    print(a,end=",")


n=int(input("enter a number ="))
z=0
while n>0:
    a=n%10
    z=z+a
    n=int(n/10)
    print("sum of digits is",z)

####                                 STRINGS

str1='computer'
for ch in range(0,len(str1)):
    print(str1[ch],end=' ')


str1='computer'
i=0
while i<len(str1):
    print(str1[i],end=' ')
    i+=1


num=int(input("enter a number:"))
original=num
reversed_num=0
while num>0:
    digit=num%10
    reversed_num=reversed_num*10+digit
    num//=10
    if original==reversed_num:
        print("{}is a palindrome")
    else:
        print("{}is not a palindrome")

str=input("enter a string")
l=len(str)
index=0
while (index<p):
    if (str[index]==str[p]):
        index=index+1
        p=p-1
    elif:
        print("string is not a plaindrome")
    else:
        print("string is a palindrome")




str1=input("enter line:")
str2="is"
L= str1.split()
cnt=0
for i in L:
    if i ==str2:
        cnt+=1
        print("substring is appearig:",cnt)



    

