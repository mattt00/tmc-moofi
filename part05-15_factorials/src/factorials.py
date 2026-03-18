import math
def factorials(n):
    # myDict = {}
    # myDict[n] = math.factorial(n)
    # return myDict
    myDict = {}
    wynik = 1
    i = 1
    while i <= n:
        wynik *= i
        myDict[i] = wynik
        i += 1
    return myDict


if __name__ == "__main__":
    k = factorials(5)
    print(k[1])
    print(k[3])
    print(k[5])