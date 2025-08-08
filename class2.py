#Int
x = 1
y = 35656222554887711
z = -3255522

print(type(x))
print(type(y))
print(type(z))
#Float
x = 35e3
y = 12E4
z = -87.7e100

print(type(x))
print(type(y))
print(type(z))

#Complex
x = 3+5j
y = 5j
z = -5j

print(type(x))
print(type(y))
print(type(z))

# Casting

x = int(2)
y = int(2.3)
z = int(2.9)
print(x)
print(y)
print(z)

x = float(2)
y = float(2.3)
z = float(2.9)
print(x)
print(y)
print(z)


x = str("s1")
y = str(2)
z = str(3.0)
print(x)
print(y)
print(z)


# STRINGS
# indexing on strings
a = 'Awesome'
print(a[1])

# loop through the banana

for x in "banana":
    print(x)
#length of a string variable
a = ("Awesome")
print(len(a))

txt = "The best things in life are free!"
print("free" in txt)
if "free" in txt:
    print('yes its present')

print("expensive" not in txt)

#Slicing through a word
b = "Hello, World!"
print(b[2:5])
print(b[:5])
print(b[2:])

b = "Hello, World!"
print(b[-5:-2])
print(b.upper())

#concatenation
a = 'Awesome'
b= 'Work'
print(a + "     " + b)
print(a + b)

#String Format

age = 26
x = 13
txt = "my age is: "
print(txt , " " , age)
txt2 = f"my age is : {x}"
print(txt2)
txt = f"The price is {20 * 59} dollars"
print(txt)
txt = "We are so called \"Vikings\" from the north."
print(txt)









