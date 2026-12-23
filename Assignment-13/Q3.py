# Q3 - Write a programs which accepts one number and check whether it is perfect number or not.

def IsPerfect(Value):
    Sum = 0
    for i in range(1,Value):
        if (Value % i == 0):
            Sum = Sum + i

    if(Sum == Value):
        return "Number is perfect"
    else:
        return "Number is not perfect"

def main():
    No = int(input("Enter a number : "))
    print(IsPerfect(No))

if __name__ == "__main__":
    main()