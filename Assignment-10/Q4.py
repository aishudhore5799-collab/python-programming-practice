# Q4 - Write program which accepts one number and print all even numbers till that numbers.

def PrintEven(No):
    result = " "
    for i in range(2, No + 1):
        if (i % 2 == 0):
            result += str(i) +" "
    return result

def main():
    Value = int(input("Enter a number : "))
    print(PrintEven(Value))

if __name__ == "__main__":
    main()
