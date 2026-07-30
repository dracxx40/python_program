def factorial(n) :

    if n == 1 :
        print (n, end = ' = ')
        return 1

    else:
        print(n, end = ' X ')
    return n*factorial(n-1)

i = input('Enter Any Number : ')
print (factorial(int(i)))