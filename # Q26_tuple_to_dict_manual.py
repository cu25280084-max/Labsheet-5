# Q26_tuple_to_dict_manual
data = (("a", 1), ("b", 2), ("c", 3))

result = {}  

for item in data:
    key = item[0]      # first element of inner tuple → key
    value = item[1]    # second element → value
    result[key] = value  

print("Dictionary:", result)
