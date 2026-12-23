# Q2 - Write the program which accepts one number and prints count of digits in that number.
def Digit_No(No):
    Count = 0

    if(No == 0):
        Count = 1

    while(No != 0):
        No = No // 10
        Count = Count + 1

    return Count

def main():
    Value = int(input("Enter a number :"))
    print(Digit_No(Value))

if __name__ == "__main__":
    main()