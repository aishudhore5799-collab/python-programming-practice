# 8 - Write a lambda function using filter() which accepts list of numbers and returns a list of numbers divisible by both 3 and 5

DivisibleBy3_5 = lambda No : No % 3 == 0 and No % 5 == 0

ListDivisibleBy3_5 = lambda Data : list(filter(DivisibleBy3_5 , Data))

def main():
    Numbers = list(map(int , input("Enter the list of numbers :").split()))

    Result = ListDivisibleBy3_5(Numbers)

    print("Numbers divisible by 3 and 5 are : ",Result)

if __name__ == "__main__":
    main()
