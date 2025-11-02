def factorial(j):
    if j == 1:
        return j
    else :
        return j*factorial(j-1)
    
n = int(input("Enter a number : "))

if n < 0 :
    print("Sorry factorials dont exist for negative numbers")
elif n== 0 :
    print("The factorial of 0 is 1....")
else :
    print("The factorial of " ,  n , " is " , factorial(n))
        
    