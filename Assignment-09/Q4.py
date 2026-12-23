# Q4 - Write a programs which accepts one numbers and prints cube of that number

def Cube(Value):
    return Value * Value * Value

def main():

    x = int(input("Enter a number : "))
    print(Cube(x))

if __name__ == "__main__":
    main()
