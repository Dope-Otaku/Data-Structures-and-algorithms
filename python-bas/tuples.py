'''
tuple(): to create an empty tuple
count(): to count the number of a specified item in a tuple
index(): to find the index of a specified item in a tuple
+ operator: to join two or more tuples and to create a new tuple

'''

#creating an empty tuple and also initiatering with some random values

new_tuple = tuple() #or new_tuple = () #both are same\


fruits = ('apple', 'banana', 'heroine')
print(len(fruits))
print((fruits[2]))


# slicing tuples
print(fruits[0:3])


# as tuple is immutable so first we need to chnage it to list and then back to tuple

# fruits.pop() # as this will give you error because we can't modify tuples
print('original tuple: ',fruits)
fruits = list(fruits)
fruits.pop()
fruits = tuple(fruits)
print('modified tuple: ',fruits)