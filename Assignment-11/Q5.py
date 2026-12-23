# Q3 - Write the program which accepts one number ans Check whether it is palindrome or not
def Palindrome(Value):
    Rev = Reverse(Value)
    if (Value == Rev):
        return "Number is Palindrome"
    else:
        return "Number is not Palindrome"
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
    No = int(input("Enter a number : "))
    print(Palindrome(No))

if __name__ == "__main__":
    main()