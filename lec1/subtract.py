"""
Subtract thr product and sum of digits of an integer."""

num = 1234
product = 1
sum = 0

while num > 0:
    r = num % 10
    num //= 10
    product *= r
    sum += r

result = product - sum 
print(result)   

