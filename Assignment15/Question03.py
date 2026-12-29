#Write lambda function using fliter() which accepts a list of numbers and returns a list of odd number.

Odd = lambda No : (No % 2 !=0 )

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements of list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements of list is : ", Data)

    Result = list(filter(Odd,Data))

    print("List of odd elements in list is : ",Result)

if __name__ == "__main__":
    main()