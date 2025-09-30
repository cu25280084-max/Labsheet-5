# Q24_Common_elements
tuple1 = tuple(input("Enter characters of 1st tuple seprated by space: ").split())
tuple2 = tuple(input("Enter characters of 2nd tuple seprated by space: ").split())
collection=[]
for i in tuple1:
    for j in tuple2:
        if i==j:
            collection.append(i)

print("Common element in both tuples are: ",collection)


