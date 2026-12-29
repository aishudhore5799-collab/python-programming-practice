# 3 - Write a lambda function using filter() which accepts list of number and returns list of odd number.


IsOdd = lambda No : (No % 2 != 0)
ListOdd = lambda Data : list(filter(IsOdd , Data))

def main():

    Data = list(map(int,input("Enter list of numbers : ").split()))

    Result = ListOdd(Data)
    print("Odd numbers are : ", Result)


if __name__ == "__main__":
    main()