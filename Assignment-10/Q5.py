# Q5 - Write a programs which accepts one number and prints all odd numbers till that number.

def PrintOdd(No):
    result = " "
    for i in range(2, No + 1):
        if (i % 2 != 0):
            result += str(i) +" "
    return result

def main():
    Value = int(input("Enter a number : "))
    print(PrintOdd(Value))

if __name__ == "__main__":
    main()
