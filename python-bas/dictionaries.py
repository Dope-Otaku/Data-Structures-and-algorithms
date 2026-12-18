'''
dictionaries it is a collection of unordered key value data types
'''


empty_dict = {}

dt = {'key1':'pair1', 'key2':'pair2', 'key3':'pair3', 'key4':'pair4'}

person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }

person['status'] = False

print(len(person))
print(person['last_name'])
# print(person[0:4])


# removing an item or all items from the dictionary

# .pop('keyname') or .popitem() removes the last item or del removes an item with the specified key name

# syntax
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.pop('key1') # removes key1 item
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.popitem() # removes the last item
del dct['key2'] # removes key2 item

# print(person.values())

for key, value in person.items():
    print(key, value)