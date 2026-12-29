#Write lambda function using reduce() which accepts a list of numbers and returns maximum elements.

from functools import reduce

Maximum = lambda A,B : A if A > B else B

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements of list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements in list is : ",Data)

    Result = reduce(Maximum,Data)

    print("Largest element in list is : ",Result)

if __name__ == "__main__":
    main()