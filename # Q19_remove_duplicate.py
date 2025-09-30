# Q19_remove_duplicate
user_input=input("Enter elements seprated by space: ").split()
conv1=list(user_input)
new=[]
for char in conv1:
    if char in new:
        pass
    else:
        new.append(char)
conv2=tuple(new)
print("New tuple is: ",conv2)
