x = [1,2,4,5,5]

def funcWithType (mustBeNum: int) -> str:
    result = mustBeNum + 2
    
    return type(result) 

""" 
lambdaFunc = set(map(lambda x:x+x, x))
print(lambdaFunc) """

print(f"{funcWithType(2)}")
# funcWithType(2)

