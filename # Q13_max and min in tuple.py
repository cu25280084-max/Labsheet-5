# Q13_max and min in tuple
user_input=tuple(map(int,input("Enter Numbers seprated by space: ").split()))
max=user_input[0]
min=user_input[0]
for char in user_input:
    if char>max:
        max=char
    elif char<min:
        min=char
print("maximum number in the tuple is: ",max)
print("minimum number in the tuple is: ",min)