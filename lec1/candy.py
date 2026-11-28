"""
Problem Statement: 1431

There are n kids with candies. You are given an integer array candies,
where each candies[i] represents the number of candies the i-th kid has,
and an integer extraCandies, 
denoting the number of extra candies that you have.
Return a boolean array result of length n, where result[i] is true if,
after giving the i-th kid all the extraCandies,
they will have the greatest number of candies among all the kids,
or false otherwise.
Note that multiple kids can have the greatest number of candies.
"""
candy = [2, 3, 5, 1, 3]
max = -1
result = []
extra_candies = 3

for c in candy:
    if max < c:
        max = c

while i < len(candy):
    if candy[i] + extra_candies >= max:
        result.append("True")
    
    else:
        result.append("False")
    
    i +=1    

print(result)            
        
