import random as rd

lst = rd.sample(range(1, 100), 10)
total = 0
for digit in lst: 
    total += digit
    total = total / 10
lst.sort()
print(lst)
print(round(total))
