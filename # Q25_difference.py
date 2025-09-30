# Q25_difference
tuple1 = tuple(input("Enter elements of the 1st tuple separated by space: ").split())
tuple2 = tuple(input("Enter elements of the 2nd tuple separated by space: ").split())

diff = ()

for i in tuple1:
    if i not in tuple2:
        diff += (i,)

print("The difference between the two tuples is:", diff)
