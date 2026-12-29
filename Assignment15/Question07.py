#Write lambda function using filter() which accepts a list of string and 
#returns a list of string having length greater than 5.

Greater = lambda str : len(str) > 5

def main():
    Data = list()
    Size = int(input("Enter number elements of elements you want in list : "))

    print("Enter list of elements : ")
    for i in range(Size):
        Str1 = input()
        Data.append(Str1)

    print("Elements of list is : ",Data)

    Result = list(filter(Greater,Data))
    
    print("String having length greater than 5 is ",Result)

if __name__ == "__main__":
    main()