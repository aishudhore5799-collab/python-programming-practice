# 2 - Write a lambda function using filter() which accepts list of number and returns a list of even number.

IsEven = lambda No : (No % 2 == 0)
ListEven = lambda Data : list(filter(IsEven , Data))

def main():

    Data = list(map(int,input("Enter list of numbers : ").split()))

    Result = ListEven(Data)
    print("Even numbers are : ", Result)


if __name__ == "__main__":
    main()