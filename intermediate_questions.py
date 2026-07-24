"""
Given a list of numbers, return a list where each number is multiplied by 10. 

number = lambda num:num*10
li = [12,10,25,45,36,15,95,75,36]
res = list(map(number,li))
print(res)

From a list of numbers, filter out all numbers divisible by 3.

number = lambda num:num%3==0
li = [12,10,25,45,36,15,95,75,36]
res = list(filter(number,li))
print(res)

Find the maximum number in a list using reduce().

from functools import reduce
number = lambda a,b:a if a>b else b
li = [12,10,25,45,36,15,95,75,36]
res = reduce(number,li)
print("max number is",res)

Given a list of names, use map() to return names with their first letter capitalized.

li = ["sanjeev","vikas","vijay","nikhil","raju"]
res = list(map(str.title,li))
print(res)

Given a list of strings, filter out only palindrome words using filter(). 

li = ["sanjeev","naman","abcba","nikhil","raju","mam"]
checkPalindrome = lambda var:var==var[::-1]
pal = list(filter(checkPalindrome,li))
print(pal)


"""
li = [12,121,36,363,45,454,65,656]
checkPalindrome = lambda val:val==int(str(val)[::-1])
pal = list(filter(checkPalindrome,li))
print(pal)
