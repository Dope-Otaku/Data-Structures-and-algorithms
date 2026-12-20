import json, csv


txt = open('./sample.txt', 'r')
# print(txt.read())
print(len(txt.read()))
txt.close()


# python dictionary
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}

with open('./sample2.txt', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=4)


with open('sd.csv', 'r') as f:
    csv.reader(f)