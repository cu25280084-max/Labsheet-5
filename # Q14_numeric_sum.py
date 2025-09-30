# Q14_numeric_sum
user_input = tuple(input("Enter elements separated by space: ").split())
total=0
for char in user_input:
    if char.isdigit():
        total+=int(char)

print("Sum of numeric value in tuple is: ",total)



