# Q2 - Write a progran which accepts one number and prints sum of first N natural numbers.

def N_sum(No):
    result = 0
    for i in range(1,No + 1, 1):
        result = result + i

    return result

def main():
    value = int(input("Enter a number :"))
    print(N_sum(value))

if __name__ == "__main__":
    main()
