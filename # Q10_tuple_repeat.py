# Q10_tuple_repeat
user_input = tuple(input("Enter elements separated by space: ").split())
times = int(input("Enter how many times you want to repeat the tuple: "))

result = user_input * times
print("Repeated Tuple:", result)
