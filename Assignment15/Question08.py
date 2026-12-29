#Write lambda function using filter() which accepts a list of numbers and 
#returns a list of numbers divisible by 3 and 5.

Division = lambda No : No % 3 == 0 and No % 5 == 0

def main():
    Data = list()
    Size = int(input("Enter number of elements you want in list : "))

    print("Enter elements of list : ")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Elements of list is : ",Data)

    Result = list(filter(Division,Data))

    print("Numbers divisible by 3 and 5 is : ",Result)

if __name__ == "__main__":
    main()