# Q1 - Write a programs which accepts length and width of reactangle and prints area

def RectangleArea(Length,Width):
    Area = Length * Width
    return Area

def main():
    Length = int(input("Enter length of Rectangele : "))
    Width = int(input("Enter width of Rectangle : "))
    print("Area of Rectangle is : " ,RectangleArea(Length,Width), "Sq.unit")

if __name__ == "__main__":
    main()