num = 121

temp = num
rev = 0

if temp < 0:
    print(False)
    
else:    
    while temp > 0:
     r = temp % 10
     temp //= 10
     rev = rev*10 + r


if rev == num:
    print("yes")
else:
    print("no")        