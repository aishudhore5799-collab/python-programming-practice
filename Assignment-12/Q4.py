# Q4 - Write a program which accepts one numbers and prints that many numbers starting from 1.
def PrintNo(Value):
    Result = ""
    for i in range(1,Value + 1):
        Result += str(i)+" "

    return Result

def main():
    No = int(input("Enter a number :"))
    print(PrintNo(No))


if __name__ == "__main__":
    main()
