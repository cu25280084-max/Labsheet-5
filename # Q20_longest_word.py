# Q20_longest_word
user_input=tuple(input("Enter characters seprated by space: ").split())
coll=[]
for i in user_input:
    length=len(i)
    coll.append(length)
coll.sort()
print("Length of longest word in the tuple is: ", coll[-1])

