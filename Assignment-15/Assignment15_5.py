# 5 - Write a lambda function using reduce() which accepts list of number and returns maximum elements.

from functools import reduce

Maximum = lambda No1,No2 : No1 if No1>No2 else No2
ListMax = lambda Data : reduce(Maximum , Data)

def main():
    Data = list(map(int,input("Enter list of numbers :").split()))

    Result = ListMax(Data)

    print("Maximum number is : ",Result)

if __name__ == "__main__":
    main()