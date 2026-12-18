language = 'python'

lst = [i for i in language]
print(lst)


even_numbers = [i for i in range(21) if i%2==0]
print(even_numbers)

sum_of_num = lambda a, b, c, d: a + b + c + d
print(sum_of_num(1,2,3,4))

def power(x):
    return lambda n : x ** n

cube = power(2)(3)   # function power now need 2 arguments to run, in separate rounded brackets
print(cube)          # 8
two_power_of_five = power(2)(5) 
print(two_power_of_five)  # 32


numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

res = [i for i in numbers if i > 0]
print(res)


names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
# output = ['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']


# output = [(' ').join(name) for sublist in names for name in sublist]
# print(output)


countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# output:
# [{'country': 'FINLAND', 'city': 'HELSINKI'},
# {'country': 'SWEDEN', 'city': 'STOCKHOLM'},
# {'country': 'NORWAY', 'city': 'OSLO'}]

output = [dict(country=name[0], city=name[1]) for sublist in countries for name in sublist]
print(output)