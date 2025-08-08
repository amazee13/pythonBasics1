# to get the version of python
import sys
print(sys.version)
print('hello')

#condition statements
if 5>2:
    print ('5 is greater then 2')
    print('nested print ')

if (10 < 20):
    print('10 is less then 20')
else:
    print('20 is greater')


# Variables
x= 10
y = 'ten'
print('the values of x and y :',x,y)

"""
Multiple line comment 
is just like that
"""

x = 4
x = 'silly'
print (x)


# type of variables
x = 10
y= 19.88
z= 'this world is awesome'
print(type(x))
print(type(y))
print(type(z))

# case sensitive

a = 10
A = 99
print('the value of a:', a , A)

# one value to multiple variables
x = y = z = 'orange'
print(x)

#unpack the list
fruits = ['apples', 'orange', 'banana']
x = y = z = fruits
print(x)

# multiple variables separated by comma and Concatenation
x = 'my'
y = 'name'
z = 'kitty'
print(x,y,z)
print(x + y + z)

#adding variables in print
a = 10
b = 2
print (a + b)


#functions
x = 'awesome'   #outside a function
def myfn():
    x = 'fantastic'  #inside a function
    print("I am going to print the variable: " + x)


myfn()   #calling a function
print ("Calling a variable after a function " + x)

x= 'Simple Variable'
def fn():
    global x
    x = 'GLOBAL VARIABLE'
    print('the value of variable is:' , x)

fn()
print('Calling a variable outside the function: ', x)