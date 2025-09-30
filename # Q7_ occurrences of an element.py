# Q7_ occurrences of an element
user_input=tuple(input("Enter elements seprated by space: ").split())
element=input("Enter the element: ")
count=0
for char in user_input:
    if char==element:
        count+=1
print("Element occur in the tupple ",count," time")

