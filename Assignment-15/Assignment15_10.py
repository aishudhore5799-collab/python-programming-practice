# 10 - Write a lambda function using filter() which accepts list of numbers and returns the count of even numbers.

IsEven = lambda No : No % 2 == 0

EvenCount = lambda Data : len(list(filter(IsEven , Data)))

def main():
    Numbers = list(map(int,input("Enter list of numbers :").split()))

    Result = EvenCount(Numbers)

    print("No of Even numbers in list : ",Result)

if __name__ == "__main__":
    main()