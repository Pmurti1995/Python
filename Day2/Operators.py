'''#arithmetic operators
# + - * / // % **

a=5
b=2

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b) #5^2
'''
from operator import truediv

#relational operators
# > < <= >= != ==
#return boolean values

'''a= 5
b=10

print(a>b)
print(a<b)
print(a<=b)
print(a>=b)
print(a==b)
print(a!=b)'''

#logical opearators
# and or not
#always return boolean values

# a    b   a and b     a or b    not a    not b
# t     t     t         t         f        f
# t     f     f        t        f       t
# f     t     f        t        t       f
# f     f     f        f        t       t

a=True
b =False

  


print(a and b)
print(a or b)
print(not a)
print(not b)

#relational operators
print( (1>2) and (1<2) )
print( (1<2) or (1>2) )