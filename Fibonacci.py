dp = [1, 1]
def fibonacci_ascendente(n):
    if n == 0 or n ==1:
        return dp[n]
    
    while len(dp) <= n:
        dp.append(dp[-1]+dp[-2])
    return dp[n]
memoria = {0:1, 1:1,}

def fibonacci_descendente(n): 
    if n in memoria: 
        return memoria[n]
    memoria[n] = fibonacci_descendente(n-1) + fibonacci_descendente(n-2)

def fibonacci(n): 
    if n == 0 or n == 1: 
        return 1
    
    return fibonacci(n-2) + fibonacci(n-1)

def fibonacci_recursivo(n): 
    if n < len(dp):
        return dp[n] 
    resultado =  fibonacci_recursivo(n-1) + fibonacci_recursivo(n-2)
    if n == len(dp): 
        dp.append(resultado)