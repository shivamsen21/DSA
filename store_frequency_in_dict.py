## Method 1

# n = [1,111,21212, 2, 2, 3, 3, 3]

# dict = {}
# for i in range (0,len(n)):
#     if n[i] in dict:
#         dict [n[i]] += 1
        
#     else:
#         dict[n[i]] = 1 
        
# print(dict[111])




## Method 2
nums = [5,6,7,7,1,9,111,1,1,5,1,1]

hash_map = {}
n = len(nums)

for i in range (0,n):
    hash_map[nums[i]]=hash_map.get(nums[i],0)+1
    
print(hash_map.get(7,0))