## Brute  force

# n = [5,3,2,2,1,10,5,6]
# m = [1,2,4,5,6,8,9,67]

# for num in m:
#     count = 0
#     for x in n:
#         if x == num :
#             count += 1
#     print(count)



## Optimal approach


# n = [5,3,2,2,1,10,5,6,32,56]

# m = [1,2,4,5,6,8,9,67]

# hash_list = [0] * 11

# # Step 1: Create frequency hash
# for num in n:
#     if num <= 10:
#         hash_list[num] += 1

# # Step 2: Find frequency of queries
# for num in m:
#     if num > 10 or num < 1:
#         print(0)
#     else:
#         print(hash_list[num])


## character hashinng

# s = "azyxyyzaaaa"
# q = ['d','a','y','x']

# hash_list = [0]*26
# for ch in s:
#     ascii_val = ord(ch)
#     index = ascii_val - 97
#     hash_list[index] += 1

# for ch in q:
#     ascii_val = ord(ch)
#     index = ascii_val - 97
#     print (hash_list[index])
     