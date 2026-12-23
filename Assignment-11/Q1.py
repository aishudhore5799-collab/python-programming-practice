# Q1 - Write the program which accepts one number and checks whether it is prime or not
def IsPrime(Value) :
    if (Value == 1 or Value == 0):
        return "Not a Prime Number"
    else:
        for i in range(2,Value):
            if(Value % i == 0):
                return "Not a Prime Number" 

    return "Prime Number"

def main():
    No = int(input("Enter a number :"))
    print(IsPrime(No))

if __name__ == "__main__":
    main()