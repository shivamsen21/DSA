# n = 153

# num = n
# total = 0
# nod = len(str(n))
# while num > 0:
#     ls = num % 10
#     total = total + (ls ** nod)
#     num = num // 10
# print ( total == n)

# using function 
def is_armstrong(n):
    num = n
    total = 0
    nod = (len(str(n)))
    
    while num > 0:
        last_digit = num % 10
        total = total + (last_digit ** nod)
        num //= 10
    return total == n

print(is_armstrong(153))
    