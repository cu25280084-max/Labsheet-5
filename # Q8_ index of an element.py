# Q8_ index of an element 
user_input=tuple(input("Enter elements seprated by space: ").split())
element=input("Enter the element: ")
index=0
if element not in user_input:
    print("Element doesn't exist in tuple")
else:
    for char in user_input:
        if char==element:
            index+=0
        else:
            index+=1
        if char==element:
            break
    print("Index of an element in a tuple:",index)