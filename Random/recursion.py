def fun(n):
    if n == 0: return 1
    return n * fun(n-1)  


result = fun(5)
print(result) 