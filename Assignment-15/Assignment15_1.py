# 1 - Write a lambda function using map() which accepts List of number and returns a list of square of each number.

Square = lambda No : No ** 2

Listsq = lambda Data : list(map(Square, Data))

def main():

    Data = list(map(int,input("Enter list of numbers : ").split()))
    Result = Listsq(Data)

    print("Square : ",Result)

if __name__ == "__main__":
    main()