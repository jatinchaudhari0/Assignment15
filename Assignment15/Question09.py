#Write lambda function using reduce() which accepts a list of numbers and returns produce  of all elements.

from functools import reduce
Product = lambda A,B : A * B

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements of list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements of list is : ",Data)

    Result = reduce(Product,Data)

    print("Product of all elements is : " ,Result)

if __name__ == "__main__":
    main()