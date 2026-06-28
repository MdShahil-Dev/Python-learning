# thisdict={
#     "name": "shahil",
#     "age": 34,
#     "city": "patna",
#     "state": "bihar",
# }
# print(thisdict)

##(Dictionary Items)
# cardict={
#     "car_name": "activa",
#     "model": "mustang",
#     "price": 2340000,
#     "colores": "white",
# }
# print(cardict["colores"])



##(len_)
# cardict={
#     "car_name": "activa",
#     "model": "mustang",
#     "price": 2340000,
#     "colores": "white",
# }
# print(len(cardict))



##(data_types)
# familydict={
#     "brother_name": "sabbir",
#     "state": "bihar",
#     "city": "patna",
#     "age": 34,
#     "marride": "false",
# }
# print(type(familydict))


##(Accessing Items) (topice_2)
# studentdict={
#     "name": "shahil",
#     "course": "b.etch",
#     "branch": "ai&ml",
#     "batch": 2024,
#     "roole_no": 2415740,
# }
# x=studentdict["roole_no"]
# print(x)

##(.get_use)
# studentdict={
#     "name": "shahil",
#     "course": "b.etch",
#     "branch": "ai&ml",
#     "batch": 2024,
#     "roole_no": 2415740,
# }
# x=studentdict.get("course")
# print(x)


##(Get Keys_use)
# studentdict={
#     "name": "shahil",
#     "course": "b.etch",
#     "branch": "ai&ml",
#     "batch": 2024,
#     "roole_no": 2415740,
# }
# x=studentdict.keys()
# print(x)##befor the change
# studentdict["batch"]
# print(x)##after the change



##(Get Values _use)
# studentdict={
#     "name": "shahil",
#     "course": "b.etch",
#     "branch": "ai&ml",
#     "batch": 2024,
#     "roole_no": 2415740,
# }
# x=studentdict.values()
# print(x)##befor the change
# studentdict["batch"]
# print(x)##after the change


##(item_use)
# studentdict={
#     "name": "shahil",
#     "course": "b.etch",
#     "branch": "ai&ml",
#     "batch": 2024,
#     "roole_no": 2415740,
# }
# x=studentdict.items()
# print(x)##befor the change
# studentdict["batch"]
# print(x)##after the change



##(Change Values)
# cardict={
#     "brande": "activa",
#     "modle": "mustange",
#     "price": 35420000,
# }
# cardict["price"]=5673
# print(cardict)


##(Update Dictionary)
# studentdict={
#     "name": "shahil",
#     "course": "b.tech",
#     "branch": "ai&ml",
#     "price": 456780,
# }
# studentdict.update({"name": "rahual"})
# print(studentdict)


##(Adding Items)
# studentdict={
#     "name": "shahil",
#     "course": "b.tech",
#     "branch": "ai&ml",
#     "price": 456780,
# }
# studentdict["sonu"]="daa"
# print(studentdict)


##(remove_dictionary)
# studentdict={
#     "name": "shahil",
#     "course": "b.tech",
#     "branch": "ai&ml",
#     "price": 456780,
# }
# studentdict.pop("branch")
# print(studentdict)


##(loops)
# studentdict={
#     "name": "shahil",
#     "course": "b.tech",
#     "branch": "ai&ml",
#     "price": 456780,
# }
# for i in studentdict.items():##(item_in use return in value details) 
#     print(i)




##(copy.dica)
# studentdict={
#     "name": "suchit",
#     "branch": "ai&ml",
#     "course": "b.tech",
#     "years": 2028,
# }
# mydict=studentdict.copy()
# print(mydict)


##(q2)
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# mydict = dict(thisdict)
# print(mydict)



##(Nested Dictionaries)
student1={
    "name": "shahil",
    "course": "b.tech",
    "branch": "ai&ml",
    "batch": 2024,
    "free" : 45000,
}

student2={
    "name": "shadam",
    "course": "b.farma",
    "branch": "bsc",
    "batch": 2024,
    "free" : 80000,
}
student3={
    "name": "rakesh",
    "course": "cct",
    "branch": "bsc",
    "barch": 2025,
    "free": 90000,
}
print(student1)
print(student2)
print(student3)





