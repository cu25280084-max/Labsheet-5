# Q30_elementwise_sum
tuple1 = tuple(map(int, input("Enter numbers of 1st tuple separated by space: ").split()))
tuple2 = tuple(map(int, input("Enter numbers of 2nd tuple separated by space: ").split()))

result = ()  # new tuple for element-wise sum

for i in range(len(tuple1)):
    result += (tuple1[i] + tuple2[i],)  # sum element-wise

print("Element-wise sum is:", result)
