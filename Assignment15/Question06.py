#Write lambda function using reduce() which accepts a list of numbers and returns minimum elements.

from functools import reduce
Minimum = lambda A,B : A if A < B else B

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements in list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements of list is : ", Data)

    Result = reduce(Minimum,Data)

    print("Smallest element of list is : ",Result)

if __name__ == "__main__":
    main()