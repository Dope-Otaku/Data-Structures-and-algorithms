import random, string


letters = string.ascii_letters
digits = string.digits
strange = string.punctuation

database = letters + digits + strange
# print(database[78])

def random_user_id(characs):
    pas = []
    for i in range(characs):
        pas.append(database[random.randint(0, len(database)-1)])
        # print(database[i])
    # print(pas)
    new_pas = ('').join(pas)
    return new_pas



print(random_user_id(6))