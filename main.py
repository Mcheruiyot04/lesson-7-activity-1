x=5

if(type(x)is int):
    print("true")
else:
    print("false")
    
x=9.8

if (type(x)is float):
    print("true")
else:
    print("false")
    
x=25
y=25

if(x is y):
    print("x and y have same identity")

y=30
if(x is not y):
    print("x and y have different identity")