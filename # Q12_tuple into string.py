# Q12_tuple into string
user_input = tuple(input("Enter elements seprated by space: ").split())
output=""
for char in user_input:
    output+=char
print("Tuple in string is: ",output)