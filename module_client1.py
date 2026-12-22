import arithmatic

def main():
    value1 = int(input("enter first number : "))
    value2 = int(input("enter second number : "))

    ans = arithmatic.addition(value1,value2)
    print("addition is :",ans)

    ans = arithmatic.substraction(value1,value2)
    print("substraction is :",ans)

if __name__ == "__main__":
    main()