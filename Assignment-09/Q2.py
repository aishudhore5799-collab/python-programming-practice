# Q2 - write a program which contains one function chkGreater() that accepts two numbers and the prints the greater number

def chkGreater(Val1, Val2):

    if(Val1 > Val2):
        return Val1
    else :
        return Val2

def main():
    No1 = int(input("Enter first numbers : "))
    No2 = int(input('Enter second numbers : '))

    print(chkGreater(No1 , No2),"is greater")

if __name__ == "__main__":
    main()