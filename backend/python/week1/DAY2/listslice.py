#list slice 
# start: stop: step

numbers=[10,20,30,40,50,60]
print(numbers[0:3])
print(numbers[2:5])
print(numbers[:4])
print(numbers[2:])
print(numbers[::2])
print(numbers[::3])



#negative indexing
numbers=[10,20,30,40,50,60]
print(numbers[-4:])
print(numbers[-4:-1])

#build in function
numbers=[10,30,60,10,10]
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))