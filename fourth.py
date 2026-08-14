info = {
    "key" : "value\n",
    "subjects" : ["python", "c" , "java\n"],
    "topics" : ("dict", "set\n"),
    "name" : "apna college\n",
    "learning" : "coding\n",
    "age" : 34,
    "is_adult" : True,
    "marks" : 94.4
}

# print(type(info))
# print(info["name"]) # iska use hum log dictionary me se name ke value ko nikalne ke leye use karte hai 
# print(info["subjects"])

# info["name"] = "Harshal"
# info["surname"] = "Rao"
print(info)


# --------------------------------------------------------------------------------------------------------
#NESTED DICTIONARY ------------------------------->
# student = {
#     "name" : "harshal",
#     "subjects" : {
#         "phy" : 90,
#         "chem" : 98,
#         "math" : 100,
#     }

# }
# print(student)
# print(student["subjects"])
# print(student["subjects"]["chem"])

# -----------------------------------------------------------------------------------------------------------
# info = {
#     "key" : "value",
#     "subjects" : ["python", "c" , "java"],
#     "topics" : ("dict", "set"),
#     "name" : "apna college",
#     "learning" : "coding",
#     "age" : 34,
#     "is_adult" : True,
#     "marks" : 94.4
# }

# print(info.keys()) # is ka use hum log karte hain dictionary ke keys ko dekhne ke leye 
# print(len(info)) # is ka use hum karte hain number of keys ko nekalne ke leye 
# print(info.values()) # info.values ka use karke humlog dictionary ke pure values ko nikal sakte hain 
# print(info.items())# is ke use hum log dictionary ke keys and values ko pairs ke form me nikal sakte hain 
# print(info["name"]) # isme agar humlog key ka name galat likhte hain tho ye error deyega 
# print(info.get("name"))# isme agar humog key ka name galat bhi likh de tho bhi ye kabhi error nhi dega 

# info.update({"city" : "delhi"})
# print(info)

# ---------------------------------------------------------------------------------------------
# # SET IN PYTHON ------------------------------------------------->
# collection = {1,2,3,5,"hello" , " Harshal" ,4,1}
# print(collection)
# print(type(collection))
# print(len(collection))

# f = {} # ye syntax ek empty dictionary hai na ke empty set 
# print(type(f))

# f = set() #ye syntax empty set ka hai 
# print(type(f))

# --------------------------------------------------------------------------------------------------------
# SETS METHODS ----------------------------------------------------------------->
# collection = set()
# collection.add(1) # is ka use karke hum log set me koi bhi element ko add kar sakte hai 
# collection.add(2)
# collection.add(1)
# collection.remove(2)# is ka use karke hum log set me se koi bhi element ko remove kar sakte hain 
# collection.clear() # is function ka use karke hum log set ke pure elements ko delete or remove kar sakte hain 
# print(len(collection)) # is ka use karke hum log collection naam ke set ka length pata kar sakte hain 
# print(collection)
