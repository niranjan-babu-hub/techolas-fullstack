#listmethods
 #append(item)

numbers =[1,2,3]
numbers .append (4)
numbers.append("hello")
numbers.append([3,5])
print(numbers)

#insert(index,element)

numbers =[1,2,3]
numbers.insert(0,100)
print(numbers)

#extend(iterable)

numbers=[1,2,3]
numbers.extend([3,5,6])
print(numbers)

#remove(item)

numbers=[1,3,2,3]
numbers.remove(3)
print(numbers)

#pop(index)
numbers=[1,3,2,3]
x=numbers.pop(1)
print(numbers)


#clear()-remove all elements

numbers=[1,2,3,4]
numbers.clear()
print(numbers)

#sort()- sort in place
numbers=[10,30,60,40,25]
#numbers.sort() #asc
numbers.sort(reverse=True)#dsc

print(numbers)

#reverse ()- reverse order

numbers=[10,30,60,40,25]
numbers.reverse
print(numbers)

#count 

numbers=[10,20,30,10,10]
x=numbers.count(10)
print(x)

#..............
#len() - build in function
numbers=[10,20,30,40,50]
print(len(numbers))

