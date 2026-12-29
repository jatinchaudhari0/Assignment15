#Write lambda function using fliter() which accepts a list of numbers and returns a list of even number.

Even = lambda No : (No % 2 == 0)

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements of list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements in list : ", Data)

    Result = list(filter(Even,Data))

    print("List of even numbers in list : ",Result)

if __name__ == "__main__":
    main()