# Q5 - Write a program which accepts one number and checks wheather it is divisible by 3 and 5 

def Divisible(Value):
    if (Value % 3 == 0 and Value % 5 == 0):
        return True

    else:
        False

def main():
    x = int(input("Enter a number : "))

    if (Divisible(x) == True):
        print("Divisible by 3 and 5 ")

    else :
        print("Not Divisible by 3 and 5 ")

if __name__ =="__main__":
    main()
