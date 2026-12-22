'''
#1. Python to JSON – json.dumps():- It converts Python dictionary into JSON string.
import json

d = {
    "name": "Avani",
    "age": 25,
    "city": "Ahmedabad"
}

x = json.dumps(d)

print(x)
print(type(x))
# {"name": "Avani", "age": 25, "city": "Ahmedabad"}
#<class 'str'>

#2. JSON to Python – json.loads():- It converts JSON string into Python dictionary or other Python data types.

import json

x = '{"name": "Avani", "age": 25, "city": "Ahmedabad"}'

d = json.loads(x)

print(d)
print(type(d))
print(d["name"])

#{'name': 'Avani', 'age': 25, 'city': 'Ahmedabad'}
#<class 'dict'>
#Avani


#3. JSON data into a file – json.dump():- It writes Python data into a .json file.

import json

d = {
    "name": "Avani",
    "age": 25,
    "city": "Ahmedabad"
}

file = open("data.json", "w")

json.dump(d, file, indent=4)

file.close()

print("JSON File Created Successfully")

#On Run:- JSON File Created Successfully
#{
#    "name": "Avani",
#    "age": 25,
#    "city": "Ahmedabad"
#}
'''

#4. Read JSON data from a file – json.load():- It reads JSON data from an existing file.
import json

file = open("data.json", "r")

d = json.load(file)

print(d)
print(d["name"])
print(d["age"])

file.close()

#{'name': 'Avani', 'age': 25, 'city': 'Ahmedabad'}
#Avani
#25
