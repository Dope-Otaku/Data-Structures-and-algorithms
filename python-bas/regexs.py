'''
regular expression or regex in python
'''


import re

# txt = "I love my India and i am proud of it"

# match = re.match('I love my India', txt, re.I)
# start, end = match.span()
# print(txt[start:end])


# txt = '''Python is the most beautiful language that a human being has ever created.
# I recommend python for a first programming language'''

# match = re.search('being', txt, re.I)
# start, end = match.span()
# print(txt[start:end])

txt = '''Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language'''

match = re.findall(r'[Pp]ython', txt, re.I)
# start, end = match.span()
# print(txt[start:end])
print(match)


# changed_txt = re.sub('Python|python', 'JavaScript', txt)
# print(changed_txt)