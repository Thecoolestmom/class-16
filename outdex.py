try:
    number=int(input("Enter the number"))
    print("the entered number is ",number)
except ValueError as cheese:
    print("we are the exception",cheese)


#activity 2
try:
    number1,num2=eval(input("enter the two numbers separated by comma"))
    result=number1/num2
    print(result,"is ",number1," divided by ",num2)
except ZeroDivisionError:
    print("division by zero is error")
except SyntaxError:
    print("are you braindead? read the instructions. enter the number like this '1,2'")
except:
    print("do you have the iq of trump? wrong input")
else:
    print("ayy you know how to read. no exceptions")
finally:
    print("this will execute no matter what.")


#activity 3
value=False
while not value:
    try:
        n=int(input("enter the number"))
        while n%2==0:
            print("bye")
        value=True
    except ValueError:
        print("invalid moron, you are")
    