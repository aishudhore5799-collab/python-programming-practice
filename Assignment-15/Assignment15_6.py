# 6 - Write a lambda function using reduce() which accepts list of number and returns minimum elements.

from functools import reduce 

Minimum = lambda No1,No2 : No1 if No1<No2 else No2

ListMin = lambda Data : reduce(Minimum ,Data)

def main():
    Data = list(map(int,input ("Enter the list of numbers :").split()))

    Result = ListMin(Data)

    print("Minimum number is : ",Result)


if __name__ == "__main__":
    main()
