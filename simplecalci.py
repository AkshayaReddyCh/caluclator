while True:
    try:
        a=int(input("enter a num"))
        b=int(input("enter a num"))
        c=input("enter  an operator")
        match c:
            case '+':
                print(f"sum={a+b}")
            case '-':
                print(f"diff={a-b}")
            case 'x':
                print(f"product={a*b}")
            case '/':
                print(f"div={a/b}")
            case _:
                print("invalid operator")
    except Exception as e:
        print(f"{e}")
