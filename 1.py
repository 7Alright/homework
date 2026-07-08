import numpy as np

print("=" * 50)
print("作业1：NumPy数组基础操作")
print("=" * 50)

print()
print("--- 1. 创建不同维度数组 ---")

arr1 = np.array([3, 7, 2, 9, 5])
print("1D数组:", arr1, "  形状:", arr1.shape)

arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("2D数组:")
print(arr2)
print("形状:", arr2.shape)

arr3 = np.arange(24).reshape(2, 3, 4)
print("3D数组 形状:", arr3.shape)
print(arr3)

print()
print("--- 2. 索引与切片 ---")

arr = np.array([[10, 20, 30, 40], [50, 60, 70, 80], [90, 100, 110, 120]])
print("原始数组:")
print(arr)

print("arr[1, 2] =", arr[1, 2])
print("arr[0, 1:3] =", arr[0, 1:3])
print("arr[1:, :2] =")
print(arr[1:, :2])
print("取第一列:", arr[:, 0])
print("步长取行 arr[::2] =")
print(arr[::2])

print()
print("--- 3. 形状变换 ---")

a = np.arange(12)
print("原始:", a)

b = a.reshape(3, 4)
print("reshape(3,4):")
print(b)

c = b.T
print("转置:")
print(c)

d = a.reshape(2, 6)
print("reshape(2,6):")
print(d)

e = d.ravel()
print("ravel展平:", e)

print()
print("--- 4. 矩阵基本运算（函数实现）---")

def mat_add(A, B):
    return A + B

def mat_mul_elementwise(A, B):
    return A * B

def mat_mul_dot(A, B):
    return A @ B

def mat_transpose(A):
    return A.T

A = np.array([[3, 1], [2, 5]])
B = np.array([[4, 2], [0, 3]])
print("A =")
print(A)
print("B =")
print(B)
print("加法:")
print(mat_add(A, B))
print("逐元素乘法:")
print(mat_mul_elementwise(A, B))
print("矩阵乘法:")
print(mat_mul_dot(A, B))
print("A的转置:")
print(mat_transpose(A))

print()
print("--- 5. 随机数据与统计分析 ---")

np.random.seed(123)
scores = np.random.normal(70, 15, 500)
print("生成500个成绩数据（正态分布）")

print("平均分:", round(np.mean(scores), 2))
print("标准差:", round(np.std(scores), 2))
print("方差:", round(np.var(scores), 2))
print("最高分:", round(np.max(scores), 2))
print("最低分:", round(np.min(scores), 2))
print("中位数:", round(np.median(scores), 2))
print("25%分位数:", round(np.percentile(scores, 25), 2))
print("75%分位数:", round(np.percentile(scores, 75), 2))
