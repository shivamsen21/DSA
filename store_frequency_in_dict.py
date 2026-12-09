n = [1,111,21212, 2, 2, 3, 3, 3]

dict = {}
for i in range (0,len(n)):
    if n[i] in dict:
        dict [n[i]] += 1
        
    else:
        dict[n[i]] = 1 
        
print(dict[111])