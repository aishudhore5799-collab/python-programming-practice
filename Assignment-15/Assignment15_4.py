# 4 - Write a lambda function using reduce() which accepts list of number and returns addition of all elements.

from functools import reduce

Addition = lambda No1,No2 : No1 + No1
ListAdd = lambda Data : reduce(Addition , Data)

def main():

    Data = list(map(int,input("Enter list of numbers : ").split()))
    Result = ListAdd(Data)

    print("Addition of all numbers is : ", Result)

if __name__ == "__main__":
    main()