Multiplication = lambda no1, no2 : no1 * no2

def main():
    print("Enter two numbers to find their multiplication : ")
    no1, no2 = map(int, input().split())

    Rdata = Multiplication(no1, no2)

    print(f"Multiplication of {no1} and {no2} is : {Rdata}")

if __name__ == '__main__':
    main()