names =["alice", "bob", "bob", "charlie", "david"]#list : ordered allows repeat
print(names[0]) #prints the first name in the list
names.append("eva") #adds a new name to the list

unique_names = set(names) #set : unordered, unique elements no repeats no fixed order
print(unique_names) #prints the unique names in the set

ages = {
    "alice": 25, #dict: key -> value pairs
    "bob": 30,
}
print(ages)
ages["charlie"] = 35 #adds a new key-value pair to the dictionary
print(ages)
print(ages["alice"]) #prints the age of alice