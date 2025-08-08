# list are ordered , changeable and allow duplicates
mylist = ["apples", "orange", "mangoes"]
print(mylist)

mylist = ["apples", "orange", "mangoes", "mangoes"]
print(mylist)
print(len(mylist))

list1 = ["apple", "banana", "pear"]
list2 = [20, 30, 40]
list3 = [True, False, True]

#list can be of different data types
list4 = ["macbook", 24, 18.9, True, 'laptop']
print(list4)

#constructor
nextlist = list(("eggs", "jam", "bread"))
print(nextlist)
print(nextlist[1]) #indexing

#chaning the value of a list with an existing value
list5 = ["eggs", "bread", "jam"]
list5[1] = "coffee"
print(list5)

# Adding a new value in the list at a specific place
list5 = ["eggs", "bread", "jam"]
list5.insert(2,"coffee")
print(list5)

list5.append("tea") #append in the end
print(list5)
print("###########################################################################################")
list5 = ["eggs", "bread", "jam", "coffee", "tea", "dates"]
for x in list5:
    print(x)
    print(len(list5))
print("###########################################################################################")
i = 0
while(i < len(list5)):
    print(list5[i])
    i= i +1
print("###########################################################################################")

list5 = ["eggs", "bread", "jam", "coffee", "tea", "dates"]
list6 = []
for x in list5:
    if "a" in x:
        print(list6.append(x))

    print(list6)



list7 = ["orange", "mango", "kiwi", "pineapple", "banana"]
list7.sort(reverse = True)
print(list7)

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)