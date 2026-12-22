import arithmatic

def main():
    value1 = int(input("Enter first number: "))
    value2 = int(input("Enter second number: "))

    ans = arithmatic.addition(value1, value2)
    print("Addition is:", ans)

    ans = arithmatic.substraction(value1, value2)
    print("Substraction is:", ans)

    ans = arithmatic.multiplication(value1, value2)
    print("Multiplication is:", ans)

if __name__ == "__main__":
    main()

