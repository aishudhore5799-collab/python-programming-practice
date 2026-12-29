# 7 - Write a lambda function which accepts two number and returns True if divisible by 5

IsDivisible_5 = lambda A : A % 5 == 0

def main():

    No = int(input("Enter a number : "))

    print("Number is divisible by 5 : ",IsDivisible_5 (No))

if __name__ == "__main__":
    main()