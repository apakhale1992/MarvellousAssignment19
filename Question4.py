from functools import reduce

def main():
    print("Enter input numbers to perform FMR :")
    Input = list(map(int, input().split()))
    print(f"Input numbers are : {Input}")

    Fdata = list(filter(lambda no : (no % 2 == 0), Input))
    print(f"Data after filter : {Fdata}")

    Mdata = list(map(lambda no : no ** 2, Fdata))
    print(f"Data after map : {Mdata}")

    Rdata = reduce(lambda no1, no2 : no1 + no2, Mdata)
    print(f"Data after reduce : {Rdata}")

if __name__ == '__main__':
    main()