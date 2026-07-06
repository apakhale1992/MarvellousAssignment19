powerOfTwo = lambda no : no ** 2

def main():
    no = int(input("Enter a number : "))

    res = powerOfTwo(no)

    print(f"Power of {no} is : {res}")

if __name__ == '__main__':
    main()