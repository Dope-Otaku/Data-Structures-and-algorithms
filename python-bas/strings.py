'''
strings
'''

"\n \t \\ \' \""


print("what's your fucking name?\nDope")
print("in this \"i\" will be using special chara\tcters \\")


#string formating options

first_name = 'souvik'
last_name = 'halder'

full_name = 'my first name is {} and last name is {}'.format(first_name,last_name)
print(full_name) 


# unpacking strings from a sequence 
# the easiest method

language = 'python'
a,b,c,d,e,f = language
print(a,b,c,d,e,f)