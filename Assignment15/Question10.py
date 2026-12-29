#Write lambda function using filter() which accepts a list of numbers and returns count of even numbers.

Count = lambda No : No % 2 == 0 

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements of list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements of list is : ",Data)

    Result = len(list(filter(Count,Data)))

    print("Count of even numbers in list is : ",Result)

if __name__ == "__main__":
    main()