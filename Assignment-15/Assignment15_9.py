# 9 - Write a lambda function using reduce() which accepts list of numbers and returns the product of all elements.

from functools import reduce

Product = lambda No1,No2 : No1*No2

ListProduct = lambda Data : reduce(Product,Data) 

def main():
    Numbers = list(map(int,input("Enter list of numbers :").split()))

    Result = ListProduct(Numbers)

    print("Product of all numbers is : ",Result)    

if __name__ == "__main__":
    main()