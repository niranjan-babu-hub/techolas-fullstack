#add element
my_list = [10, 20, 30]

my_list.append(40)
my_list.append("Python")

print("Updated list:", my_list)

#insert element

my_list = [10, 20, 30, 40]

my_list.insert(0, 100)
my_list.insert(2, 500)

print("Updated list:", my_list)

#extended list

list1 = [1, 2, 3]
list2 = [4, 5, 6]

list1.extend(list2)

print("Updated list:", list1)

#remove
my_list = [10, 20, 30, 20, 40, 20]

my_list.remove(20)
print("Updated list:", my_list)


#pop

my_list = [100, 200, 300, 400, 500]
last_element = my_list.pop()
removed_element = my_list.pop(1)
print("Updated list:", my_list)
print("Last removed element:", last_element)
print("Index 1 removed element:", removed_element)

#clear

students = ["Arun", "Rahul", "Anu", "Meera", "Nikhil"]
students.clear()
print("Updated list:", students)

#sort
my_list = [45, 12, 89, 23, 67, 5]
my_list.sort()
print(my_list)
my_list.sort(reverse=True)
print(my_list)

#count
numbers = [10, 20, 10, 30, 10, 40, 20]

x = numbers.count(10)
y= numbers.count(20)

print(x)
print(y)

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(numbers[:3])
print(numbers[2:6])
print(numbers[:5])
print(numbers[4:])
print(numbers[:])