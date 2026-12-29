# 8 - Write a lambda function which accepts two number and returns addition    Sum = lambda A,B : A + B

Sum = lambda A,B : A + B

def main():

    No1 = int(input("Enter a first number : "))
    No2 = int(input("Enter a second number : "))

    print("Sum of two numbers :" ,Sum(No1,No2))

if __name__ == "__main__":
    main()
