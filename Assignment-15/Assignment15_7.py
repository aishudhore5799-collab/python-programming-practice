# 7 - Write a lambda function using filter() which accepts list of strings and returns a list of strings having length greater than 5.

StringLen = lambda A : len(A)>5
StringList = lambda Data : list(filter(StringLen , Data))

def main():
    String = list(input("Enter the strings : ").split())

    Result = StringList(String)

    print("String with length greater than 5 are : ",Result)

if __name__ == "__main__":
    main()
