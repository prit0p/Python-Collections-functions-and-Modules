#example 1
list=[2,2.5,'prit',4,5.5,'bhatt',[34]]
print(list)

#example 2
numbers = [10, 20, 30, 40, 50]
x=int(input("Enter an index to access the element: "))
print("Element at index", x, ":", numbers[x])
print("Element at index x:", numbers[0])
print("Element at index 2:", numbers[2])
print("Element at index 4:", numbers[4])
print("Element at index -1 (last element):", numbers[-1])
print("Element at index -2:", numbers[-2])

#example 3
print(list)
for item in list:
    print(item,"->",type(item))
    
#example 4
print(list)
for item in list:
    print(item,"->",len(str(item)))    
     