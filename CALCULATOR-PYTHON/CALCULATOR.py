def add(num):
    return sum(num)
def sub(num):
    result=num[0]
    for i in range(1,len(num)):
        result -= num[i]
    return result
def mul(num):
    result=1
    for i in num:
        result*=i
    return result
def div(num):
    result=num[0]
    for i in range(1, len(num)):
        if num[i]==0:
            raise ZeroDivisionError("Cannot be divided by 0!!")
        result /=num[i]
    return result

while True:
    print("\n IT BEGINS HERE!")
    print("1.Addition Operation")
    print("2.Subtraction Operation")
    print("3.Multiplication Operation")
    print("4.Division Operation")
    print("5.Exit")
    choice = int(input("Enter your choice: "))
    if choice==5:
        print("Calculator doesnot work anymore!!")
        break
    try:
        n=int(input("HOW MANY NUMBERS WILL YOU ENTER?"))
        if n<=0:
            print("ENTER POSITIVE NUMBER!!")
            continue

        number=[]
        for _ in range(n):
            num=float(input("Enter number:)"))
            number.append(num)
        if choice==1:
            print("Your Result:",add(number))
        elif choice==2:
            print("Your Result:",sub(number))
        elif choice==3:
            print("Your Result:",mul(number))
        elif choice==4:
            print("Your Result:",div(number))
    except ValueError:
        print("Invalid input! Please enter a valid number:")
    except ZeroDivisionError as e:
        print(e)
    except Exception as e:
        print("An error occurred:", e)
        
        