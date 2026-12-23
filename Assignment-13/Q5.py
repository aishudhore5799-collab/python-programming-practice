# Q5 - Write a programs which accepts marks and displays grade.
# >=75 -> Distinction
# >=60 -> First class
# >=50 -> Second class
# <50 - Fail



def Grade(Value):
    if(Value >= 75):
        return "Distinction"

    elif(Value >= 60):
        return "First class"

    elif(Value >= 50):
        return "Second class"

    else:
        return "Fail"

def main():
    Marks = int(input("Enter a number : "))
    print(Grade(Marks))

if __name__ == "__main__":
    main()
