from functools import reduce

def primeNumber(no):
    for i in range(2, int(no ** 0.5) + 1):
        if no % i == 0:
            return False
    return True

def main():
    print("Enter input numbers to perform FMR :")
    Input = list(map(int, input().split()))
    print(f"Input numbers are : {Input}")

    Fdata = list(filter(primeNumber, Input))
    print(f"Data after filter : {Fdata}")

    Mdata = list(map(lambda no : no * 2, Fdata))
    print(f"Data after map : {Mdata}")

    Rdata = reduce(lambda no1, no2 : max(no1, no2), Mdata)
    print(f"Data after reduce : {Rdata}")

if __name__ == '__main__':
    main()