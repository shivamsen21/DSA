# n = 5873

# num = n
# count = 0
# while num > 0:
#     count += 1
#     num = num // 10
    
# print (count)


# In short 
from math import *
num = 5873
def count_digits(num):
    return int (log10(num) + 1) 
print (count_digits(num))