# example 1
student_data = {"name": "prit", "grade": "B", "age": 22}

student_data["grade"] = "A+"

print("Updated Dictionary:", student_data)

# example 2
all_key=student_data.keys()
all_value=student_data.values()
print("keys:",all_key)
print("values:",all_value)  

# example 3
key_list=["name", "grade", "age"]
value_list=["prit", "A+", 22]
merged_dict={}
for i in range(len(key_list)):
    merged_dict[key_list[i]]=value_list[i]
print(merged_dict)

# example 4
text = "apple"
dict_count = {}

for char in text:
    dict_count[char] = dict_count.get(char, 0) + 1

print(dict_count)