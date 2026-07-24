"""
Find the sum of all elements in a list using reduce().  

from functools import reduce
sum = lambda a,b:a+b
li = [25,12,75,36,85,12]
res = reduce(sum,li)
print(res)


Find the product of all numbers in a list.


"""
from functools import reduce
pro = lambda a,b:a*b
li = [25,12,75,36,85,12]
res = reduce(pro,li)
print(res)


