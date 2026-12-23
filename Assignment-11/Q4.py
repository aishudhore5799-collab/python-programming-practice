# Q3 - Write the program which accepts one number ans prints reverse of that numbers.
def Reverse(Value):
    Rev = 0
    if(Value == 0):
        Rev = 0

    while(Value != 0):
        Digit = Value % 10
        Rev = Rev * 10 + Digit
        Value = Value // 10

    return Rev

def main():
    No = int(input("Enter a Number :"))
    print(Reverse(No))

if __name__ == "__main__":
    main()