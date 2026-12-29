# 10 - Write a lambda function which accepts two number and returns largest number.

LargestNo = lambda A,B,C : A if A >= B and A >= C else (B if B >= C else C) # inbuilt function : max(A , B , C)
def main():

    No1 = int(input("Enter First number :"))
    No2 = int(input("Enter second number :"))
    No3 = int(input("Enter third number :"))

    print("Largest number is : " ,LargestNo(No1,No2,No3))


if __name__ == "__main__":
    main()