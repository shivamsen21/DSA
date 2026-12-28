# num = [5,6,4,2,3,1]

# num.reverse()
# print(num)



### using slicing
# num = [5,6,4,2,3,1]
# num = num[::-1]
# print(num)

### using recursion 
num = [5,6,4,2,3,1]
def reverse(num):
    if len (num) == 0:
        return []
    return [num[-1]]+reverse(num[:-1])
print(reverse(num))
