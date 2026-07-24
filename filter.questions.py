"""
Given a list of numbers, filter out only even numbers. 

checkEven = lambda num:True if num%2==0 else False
li = [12,25,15,85,36,45,75,36,96,10,259]
res = list(filter(checkEven,li))
print(res)


Filter words that have length greater than 5 from a list of strings. 


"""

li = ["sanjeev",'vikas',"vijay","raju"]
long = list(filter(lambda word:len(word)>5,li))
print(long)