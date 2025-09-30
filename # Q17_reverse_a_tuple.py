# Q17_reverse_a_tuple
user_input=input("Enter elements seprated by space: ").split()
conv1=list(user_input)
rev=conv1[::-1]
conv2=tuple(rev)
print("Reversed tuple is: ",conv2)