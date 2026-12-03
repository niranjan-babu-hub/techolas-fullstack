#creating set 
my_set={1,2,3,4,5,2}
print(type(my_set))
print(my_set)

mixed={1,"hello",3.14}
print(type(mixed))

#setmethods

#add()
numbers={20,30,40}
numbers.add(10)
print(numbers)

#update = update multipleb elements
numbers={10,20,30}
numbers.update([50,40])
print(numbers)

#remove(item)
numbers={10,20,30}
numbers.remove(10)
#numbers.remove(100)
print(numbers)

#discard() remove element
numbers.discard(100)
print(numbers)

#clear remove all elements

numbers={10,20,30}
numbers.clear()
print(numbers)

#union(set2)
numbers1={10,20,30}
numbers2={40,50,60}
x=numbers1.union(numbers2)
print(x)

#intersection(set2)
numbers1={10,20,30}
numbers2={40,50,60}
result=numbers1.intersection(numbers2)
print(result)