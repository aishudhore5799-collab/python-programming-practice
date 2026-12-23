# Q2 - Write a programs which accepts radius of a circle and width of reactangle and prints area of circle.

def CircleArea(Radius ,PI = 3.14 ):
    Area = PI * Radius * Radius
    return Area

def main():
    Radius = int(input("Enter Radius of circle : "))
    print("Area of circle : ",CircleArea(Radius), "Sq.unit")

if __name__ == "__main__":
    main()