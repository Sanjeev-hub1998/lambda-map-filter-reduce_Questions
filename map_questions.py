"""
Given a list of integers, use map() to create a new list with each number squared. 

sq = lambda num:num**2
li = [25,12,36,452,26]
res  =list(map(sq,li))
print(li)
print(res)

Convert a list of strings to uppercase using map()


"""
li = ["sanjeev",'vikas',"vijay","raju"]
uppercase = list(map(str.upper,li))
print(uppercase)