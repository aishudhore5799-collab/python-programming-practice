# Q4 - Write a programs which accepts one number and prints binary equivalent.

def Binary(Value):
    result = ""

    if (Value == 0):
        return "0"
    
    while(Value > 0):
        rem = Value % 2
        result = str(rem) + result
        Value = Value // 2

    return result

def main():
    No = int(input("Enter a number : "))
    print(Binary(No))

if __name__ == "__main__":
    main()
