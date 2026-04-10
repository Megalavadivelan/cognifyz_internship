def fibo(n):
    if n <= 0:
        print("Please enter the Positive Number")
        return
    elif n == 1:
        print("Fibonacci Series", 0)
        return
    a,b = 0,1
    print("Fibonacci Series:",a,b,end=" ")
    
    for i in range(2,n):
        c = a+b
        print(c,end="")
        a,b = b,c
        
num = int (input("Enter the Number of terms:"))
fibo(num)
    
    