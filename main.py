def calci():
    a=int(input("Enter a number: "))
    c=input("Enter an operator (+, -, *, /): ")
    if c=='=':
        return print(f"{a}")
    elif c.isdigit():
        print("enter an opertaor not digit")
        return calci()
    else:
        b=int(input("Enter another number: "))
        try:
            while(c!='='):
                match c:
                    case '+':
                        print(f"sum is {a+b}")
                        break
                    case '-':
                        print(f"diff is {a-b}")
                        break
                    case 'x':
                        print(f"product is {a*b}")
                        break
                    case '/':
                        print(f"division is {a/b}")
                        break
                    case _:
                        print("ERROR")
                        break
        except ZeroDivisionError:
            print("div by zero is inavlid")
        except ValueError:
            print("invalid syntax")
        except Exception as e:
            print(f"{e}-invalid")

while True:
    calci()
