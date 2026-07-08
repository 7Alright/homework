import numpy as np
np.set_printoptions(precision=4, suppress=True)
print("练习 2：索引与切片")
arr2 = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print("原始数组 arr2:")
print(arr2)
part1 = arr2[1, 0:3]
print(f"\n1. 第 2 行的第 1~3 列: {part1}")
part2 = arr2[:, 2]
print(f"2. 所有行的第 3 列: {part2}")
part3 = arr2[::2, :]
print("3. 奇数行（步长切片）:")
print(part3)