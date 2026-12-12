res=None
oprn=''
while True:
    try:
        if res is None:
            a=(input("enter a number"))
            res=a
            oprn=a
        else:
            pass
        c=input("enter an operator")
        if  c=='=':
            print(oprn)
            print(f"result={res}")
            break
        b=(input("enter a num"))
        oprn=oprn + c + b
        match (c):
            case '+':
                res=int(res)+int(b)
            case '-':
                res=int(res)-int(b)
            case 'x':
                res=int(res)*int(b)
            case '/':
                res=int(res)/int(b)
            case _:
                print("invalid operator")
    except ZeroDivisionError:
        print("division by zero is invalid")
        break
    except ValueError:
        print("invaid syntax")
    except Exception as e:
        print(f"{e}")
