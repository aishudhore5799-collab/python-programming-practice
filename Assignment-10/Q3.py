# Q3 - Write a programs which accepts one numbers and print Factorial of that numbers.
def Factorial(No):
    if (No == 0):
        return 1
    
    result = 1
    for i in range (1,No + 1):
        result = result * i

    return result

def main():
    Value = int(input("Enter a numbres :"))
    print(Factorial(Value))

     

if __name__ =="__main__":
    main()
