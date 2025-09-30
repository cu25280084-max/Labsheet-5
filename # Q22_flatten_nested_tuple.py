# Q22_flatten_nested_tuple
nested_tuple = (1, 2, (3, 4, 5))
new = ()

for i in nested_tuple:
    if isinstance(i, tuple):
        new += i
    else:
        new += (i,)

print("The flattened nested tuple is:", new)
