# name = "Jphn"
# age = 30
# sal = 150000

#Approach1
name, age, sal = "John", 30, 150000.4
print(name, age, sal)

#Approach2
#Name is :John
#Age is : 30
#Salary is : 150000

#print("Name is :"+name) #valid because it is string
#print("Age is :"+age) #not valid

# print("Name is :",name) # also valid
# print("Age is:", age) #valid
# print("Salary is :", sal)

#Approach 3
# %s->string %d ->int %g->decimal

print("Name:%s age:%d Salary:%g "%(name,age,sal))
print("Age:%d Name:%s Salary:%g "%(age,name,sal))

#Approach 4 {}  format()
print("Name:{} Age:{} Salary:{} ".format(name, age, sal))

#Approach 4 {}  format() with index
print("Name:{0} Age:{1} Salary:{2} ".format(name, age, sal))
print("Salary:{2} Name:{0} Age:{1} ".format(name, age, sal))

#print in next line
print("Welcome to \n python") #next line
print("Welcome to\tpython") #tab line


