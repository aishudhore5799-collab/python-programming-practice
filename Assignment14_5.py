# 5 - Write a lambda function which accepts two number and returns True if number is even oterwiae false.

CheckEven = lambda A : A % 2 == 0

def main():

    No = int(input("Enter a number : "))

    print("Number is Even : ",CheckEven(No))

if __name__ == "__main__":
    main()

