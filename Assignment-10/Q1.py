# Q1 - Write a programs which accepts one number and prints multiplication table  of that number.

def Table(Value):
    result = ""
    for i in range(1,11,1):
        result += str(Value * i) + " "

    return result

def main():
    No = int(input("Enter a number : "))
    print(Table(No))

if __name__ == "__main__":
    main()
