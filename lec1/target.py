
nums = [2, 5, 6, 1, 4, 3, 7, 0]
ans = []

target = 7

for i in range(0, len(nums)-1):
    for j in range(i + 1, len(nums)):
        if target == nums[i] + nums[j]:
            pair = (i, j)
            ans.append(pair)
            
        j+=1
    i+=1            
            
print(ans)