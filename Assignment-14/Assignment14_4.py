# 4 - Write a lambda function which accepts two number and returns minimum number.

MinimumNo = lambda A,B : A < B

def main():
     
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    if (MinimumNo(No1 , No2)):
        print(No1, "is Minimum")
    else :
        print(No2 ,"is Minimum")

if __name__ == "__main__":
    main()
     
