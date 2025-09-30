# Q16_tuple_alp_sort
user_input=input("Enter Aplphabets seprated by space: ").split()
conv = tuple(user_input)
temp=list(conv)
temp.sort()
conv2=tuple(temp)
print("Sorted tuple is",conv2)
