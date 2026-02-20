# example 1
from turtle import color


fruits = ["apple", "banana", "orange"]
for fruits in fruits:
    print(f"currunt fruit is {fruits}")
    
# example 2    
num=[50,30,20,10,40]
new_num=sorted(num)
print("original list is:",num)
print("sorted list is:",new_num)

num.sort()
print("list after sort method:",num)

# example 3
colour=[]
colour.append("red")
colour.append("blue")
print("list after append:",colour)
colour.insert(1,"green")
print("list after insert:",colour)
