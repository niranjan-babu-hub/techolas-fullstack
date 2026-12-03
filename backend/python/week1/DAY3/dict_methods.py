user={
    "name":"niranjan",
    "age":21,
    "city":"malappuram"
}
print(user)
print(type(user))
print(user['name'])
user['name']='fahad'
print(user)


#dict methods

#key()
result= user.keys()
print(result)

#values
a=user.values()
print(a)

#items 

b=user.items()
print(b)


#get 

c=user.get('address','2street')
print(c)

#pop

d=user.pop('name')
print(d)

#update
marks={
    'python':20,
    'react':30,
    'javascript':20,
}
user.update(marks)
print(user)

#clear- remove all item 
user.clear()
print(user)

