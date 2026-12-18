'''
hots or high order thinking solutions or functions

'''


# functions as a parameter


def sum_numbers(x):
    return sum(x)

def high_func(f, lst):
    summation = f(lst)
    return summation

print(high_func(sum_numbers, [1,2,3,4,5]))



# decorators

def greeting():
    return "hi, How are you?"

def uppercase_decorator(function):
    def wrapper(*args):
        func = function(*args)
        upper = func.upper()
        return upper
    return wrapper

def split_text(function):
    def wrapper(*args):
        func = function(*args)
        spliited = func.split()
        return spliited
    return wrapper
@split_text
@uppercase_decorator
def greet(gr):
    return gr

print(greet("chal bhenkelode"))

g = uppercase_decorator(greeting)
print(g())


# map , filter and reduce

#lets find the squared numbers

numbers = [1,2,3,4,5,6]

def square(c):
    return c ** 2

result = map(square, numbers)
print(list(result))

# the same can be achieved by this also
result2 = map(lambda x:x**2, numbers)
print(list(result2))


def is_even(x):
    return True if x%2==0 else False

res_filter = filter(is_even, numbers)
print(list(res_filter))

# the same can be achieved by this also
res_filter2 = filter(lambda x:x%2==0, numbers)
print(list(res_filter2))


# Use map to create a new list by changing each country to uppercase in the countries list
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']

output = list(map(lambda cont: cont.upper(),countries))
filter_output = list(filter(lambda x: "land" not in x,countries))
print(output)
print(filter_output)