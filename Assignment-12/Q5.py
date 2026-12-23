# Q5 -  Write a program which accepts one numbers and prints that many numbers in reverse order

def PrintNoRev(Value):
    Result = " "
    for i in range(Value,0,-1):
        Result += str(i) + " "

    return Result

def main():
    No = int(input("Enter a number :"))
    print(PrintNoRev(No))

if __name__ == "__main__":
    main()