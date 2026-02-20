#example 1
fruits = ["apple", "banana"]
fruits.append("orange")
print("After append:", fruits) 
fruits.insert(1, "orange")
print("After insert at index 1:", fruits) 

#example 2
list1 = [10,20,30,40,50,60]
removed_item = list1.pop(2) 
print("Removed item:", removed_item)
print("List after pop:", list1)
removed_item = list1.remove(40) 
print("List after remove 40:", list1)   
