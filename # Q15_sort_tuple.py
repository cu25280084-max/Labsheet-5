# Q15_sort_tuple
user_input = tuple(map(int, input("Enter elements separated by space: ").split()))
temp = list(user_input)
temp.sort()
sorted_tuple = tuple(temp)
print("Original tuple:", user_input)
print("Sorted tuple:", sorted_tuple)