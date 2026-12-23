# Q2 -  Write a program which accepts one numbers and prints its factors.

def Factors(Value):
    Result = " "
    for i in range(1,Value + 1):
        if(Value % i == 0):
            Result += str(i)+" "

    return Result

def main():
    No = int(input("Enter a number :"))
    print(Factors(No))

if __name__ == "__main__":
    main()