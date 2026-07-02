##def message():
##    stuname="daksh"
##    sturoll=30
##    studentname=input("enter your name")
##    studentroll=int(input("enter your roll no"))
##    if stuname==studentname and sturoll==30:
##        print("you are student of ATSBV")
##    else:
##        print("you are not from ATSBV")
##    
##passvalue=9955
##userpass=int(input("enter your password"))
##
##if passvalue!=userpass:
##    
##    while passvalue!=userpass:
##        userpass=int(input("enter your password"))
##        if passvalue==userpass:
##            message()
##            
##        
##else:
##    message()
##
def notice():
    stuname="daksh"
    prbenpre=190
    humanname=input("enter your name")
    prbenchpress=int(input("enter your prbenpre"))
    if stuname==humanname and prbenpre==190:
        print("your physic is too good")
    else:
        print("your physic is fair")

passcode=2995
usercode=int(input("enter your password"))

if passcode!=usercode:

    while passcode!=usercode:
          usercode=int(input("enter your password"))
          if passcode==usercode:
            notice()

else:
    notice()
