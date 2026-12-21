import sys 
def main():
    x = eval(input("Enter a x :"))

    print("Data Type : ", type(x))
    print("Memory Address :", id(x))
    print("Size in bytes :", sys.getsizeof(x))

if __name__ == "__main__":
    main()