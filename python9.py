a = int(input("enter first number"))
b = int(input("enter second number"))
c = int(input("enter third number"))
# first find the maximum between a and b
max1 = a if a>b else b
# then compare the result with c
maximum =max1 if max1 > c else c
# display the maximum number 
print ("maximum number is;", maximum) 