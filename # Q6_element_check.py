# Q6_element_check
user_input = tuple(input("Enter elements separated by space: ").split())
element = input("Enter the element: ")

if element in user_input:
    print("YES, element exists in the tuple")
else:
    print("NO, element doesn't exist in the tuple")
