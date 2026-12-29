#Write lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

Square = lambda No : No * No

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))
    print("Enter elements : ")
    for i in range(Size):
        No1 = int(input())
        Data.append(No1)

    print("Elements in list : ",Data)

    Result = list(map(Square,Data))
    print("Square of elements in list is : ",Result)

if __name__ == "__main__":
    main()