import numpy as np
np.set_printoptions(precision=4, suppress=True)
print("练习 3：矢量化运算与聚合函数")
np.random.seed(42)
A = np.random.randint(1, 10, size=(2, 3))
B = np.random.randint(1, 10, size=(2, 3))
print(f"数组 A:\n{A}")
print(f"\n数组 B:\n{B}")
elem_mul = A * B
print(f"\n1. 逐元素乘法 A * B:")
print(elem_mul)
mat_mul = A @ B.T
print(f"\n矩阵乘法 A @ B.T:")
print(mat_mul)

arr3 = np.array([[1, 2], [3, 4]])
print(f"\n2. 数组 [[1,2],[3,4]]:")
row_sum = np.sum(arr3, axis=1)
col_sum = np.sum(arr3, axis=0)
print(f"按行求和 : {row_sum}")
print(f"按列求和 : {col_sum}")

arr4 = np.array([1.2, 3.5, 2.8])
print(f"\n3. 数组 {arr4}:")
print(f"均值: {np.mean(arr4):.4f}")
print(f"标准差: {np.std(arr4):.4f}")
print(f"四舍五入: {np.round(arr4)}")