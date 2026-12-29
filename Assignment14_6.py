# 6 - Write a lambda function which accepts two number and returns True if number is odd oterwiae false.

CheckOdd = lambda A : A % 2 != 0

def main():

    No = int(input("Enter a number : "))

    print("Number is Odd : ",CheckOdd(No))

if __name__ == "__main__":
    main()