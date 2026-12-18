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