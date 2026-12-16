'''
strings
'''

"\n \t \\ \' \""


# print("what's your fucking name?\nDope")
# print("in this \"i\" will be using special chara\tcters \\")


#string formating options

first_name = 'souvik'
last_name = 'halder'

full_name = 'my first name is {} and last name is {}'.format(first_name,last_name)
# print(full_name) 


# unpacking strings from a sequence 
# the easiest method

language = 'python'
a,b,c,d,e,f = language
print(a,b,c,d,e,f)

# the second method is by accessing the index
print(language[0]) #p


#slicing through a string and reversing a string

print(language[0:4])
print(language[::-1])

# string methods

# 1. capitalize()
print(language.capitalize()) #PYTHON

# 2. count() counts the occurences of substring within the string
term = "hi my nam is souvik kumar halder and i like to coding"
print(term.count('i'))

# 3. find() it finds the the text's index within the string
print(language.find('n')) 

# 4. format() as i have already seen above
full_name = 'my first name is {} and last name is {}'.format(first_name,last_name)
print(full_name) 

# 5. join() returns a concatenated string
op = ['a', 'b', 'c', 'd', 'e']
res = ' '.join(op)
print(res)

# 6. strip() removes all givem characters from the begining and end of the string
challenge = 'thirty, days, of,  pythoonnn'
result = challenge.strip('noth')
print(result)

# 7. split(): Splits the string, using given string or space as a separator
print(challenge.split())
print(challenge.split(', '))