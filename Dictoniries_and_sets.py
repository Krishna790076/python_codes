# Dictionary are used to store values in key:value pairs
# they are unordered , mutable & don't allow duplicate keys

# info ={
#     "key" : "value",
#     "name" : "krishna",
#     "role" : "data engineer"
# }

# print(info)

# print(info["name"])

# info["role"] = "Dentist"

# print(info)

info ={
    "key" : "value",
    "name" : "krishna",
    "role" : "data engineer",
    "score" : {
        "math" : 20,
        "chem" : 30,
        "phy" : 19
    }
}

# print(info["score"]["math"])

# print(info.keys())  #retun all the keys
# print(info.values()) #retun all the vlaues
# print(info.items()) # return all key value pairs as tuple
print(info.get("key"))