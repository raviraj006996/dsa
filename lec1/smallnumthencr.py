nums = [9, 2, 2, 5, 4, 7]
ans = []

for i in nums:
    count = 0
    for j in nums:
        if j < i:
            count += 1
    ans.append(count)

print(ans)             
