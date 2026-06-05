import json


student = {
"name":"Nafih",
"course":"Python"
}


with open("data.json","w") as file:
    json.dump(student,file)



with open("data.json","r") as file:
    data=json.load(file)


print(data)