# 3 - Write a lambda function which accepts two number and returns maximum number.

MaximumNo = lambda A,B : A > B

def main():


    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    if (MaximumNo(No1 , No2)):
        print(No1, "is Maximum")
    else :
        print(No2 ,"is Maximum")

if __name__ == "__main__":
    main()