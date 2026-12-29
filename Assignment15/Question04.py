#Write lambda function using reduce() which accepts a list of numbers and returns addition of all elements.

from functools import reduce

Add = lambda A,B : A + B
def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements of list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements of list is : ",Data)

    Result = reduce(Add,Data) 

    print("Addition of elements of list is : ",Result)

if __name__ == "__main__":
    main()