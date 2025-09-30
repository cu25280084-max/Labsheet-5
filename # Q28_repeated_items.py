# Q28_repeated_items
user_input=tuple(input("Enter characters seprated by space: ").split())
rep=[]
Repeated_items=[]
for i in user_input:
    if i in rep:
        Repeated_items.append(i)
    else:
        rep.append(i)
print("Repeated items in a tuple is: ",Repeated_items)


