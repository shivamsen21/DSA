## Recursion using parameter 
## print numbers from 1 to n using recursion

def func(x,n):
    if x > n:
        return
    print(x)
    func(x+1,n)
func(1,5)