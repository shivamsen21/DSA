## Recursion using parameter 
## print numbers from 1 to n using recursion (Head Recursion)

# def func(x,n):
#     if x > n:
#         return
#     print(x)
#     func(x+1,n)
# func(1,5)

# print x,N times (Tail Recursion)
def func(x,n):
    if n == 0:
        return 
    func(x,n-1)
    print(x)
func(15,3)