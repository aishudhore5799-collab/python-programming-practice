# 1 - Write a lambda function which accepts one number and returns square of that number.

Square = lambda A : A**2

def main():

    No = int(input("Enter a number :"))
    print("Square is :",Square(No))


if __name__ == "__main__":
    main()