# Q29_same_items
user_input = tuple(input("Enter elements separated by space: ").split())

if user_input.count(user_input[0]) == len(user_input):
    print("YES, all the items in the tuple are the same")
else:
    print("NO, all the items in the tuple are not the same")
