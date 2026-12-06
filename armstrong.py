n = 153

num = n
total = 0
nod = len(str(n))
while num > 0:
    ls = num % 10
    total = total + (ls ** nod)
    num = num // 10
print ( n == total)