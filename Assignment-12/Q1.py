# Q1 - Write a program which accepts one Chracter and checks whether it is vowel or consonant

def IsVowel(Char):
    if Char.lower() in "aeiou":
        return "vowel"
    else:
        return "Consonant"

def main():
    letter = input("Enter a character :")
    print(IsVowel(letter))

if __name__ == "__main__":
    main()