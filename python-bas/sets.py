'''
sets is basically unordered and un-indexed distinct collection of elements.
'''


# let's create a set
# new_set = set()
new_set = {'item1', 'item2', 'item3', 'item4'}
print(len(new_set))


#to access these sets we need to use loops
if 'item1' in new_set:
    print("found")

#we can add in a set using add function
new_set.add('item5')
print(new_set)
# to add multiple items we can use update 
new_set.update(['item6', 'item7', 'item8'])
print(new_set)

#removing items from a set -> we can use remove, discard and pop don't use [pop] it will remove random item from the set
new_set.discard('item4')
# new_set.remove('item4')
print(new_set)