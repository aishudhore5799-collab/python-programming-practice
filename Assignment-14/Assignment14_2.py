# 2 - Write a lambda function which accepts one number and returns cube of that number.

Cube = lambda A : A ** 3

def main():

    No = int(input("Enter a number :"))
    print("Cube is :" ,Cube(No))

if __name__ == "__main__":
    main()