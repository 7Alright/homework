import numpy as np
import time

print("=" * 50)
print("练习1：矩阵运算与性能优化")
print("=" * 50)

# 任务1：矩阵乘法
print()
print("任务1：矩阵乘法性能对比")
np.random.seed(42)
A = np.random.rand(1000, 2000)
B = np.random.rand(2000, 3000)

t1 = time.time()
r1 = np.dot(A, B)
t2 = time.time()
print("np.dot:", round(t2 - t1, 4), "秒")

t1 = time.time()
r2 = A @ B
t2 = time.time()
print("@:", round(t2 - t1, 4), "秒")

t1 = time.time()
r3 = np.matmul(A, B)
t2 = time.time()
print("np.matmul:", round(t2 - t1, 4), "秒")
print("结果一致:", np.allclose(r1, r2) and np.allclose(r2, r3))

# 任务2：内存布局
print()
print("任务2：C顺序 vs F顺序")
size = 1000
arr_c = np.random.rand(size, size)
arr_f = np.asfortranarray(arr_c)

t1 = time.time()
np.sum(arr_c, axis=1)
t2 = time.time()
t_c_row = t2 - t1

t1 = time.time()
np.sum(arr_f, axis=1)
t2 = time.time()
t_f_row = t2 - t1

t1 = time.time()
np.sum(arr_c, axis=0)
t2 = time.time()
t_c_col = t2 - t1

t1 = time.time()
np.sum(arr_f, axis=0)
t2 = time.time()
t_f_col = t2 - t1

print("C按行:", round(t_c_row, 4), "秒", " F按行:", round(t_f_row, 4), "秒")
print("C按列:", round(t_c_col, 4), "秒", " F按列:", round(t_f_col, 4), "秒")

# 任务3：out参数
print()
print("任务3：避免临时内存分配")
X = np.random.rand(500, 500)

t1 = time.time()
res1 = X**2 + 2*X + 1
t2 = time.time()
print("普通方式:", round(t2 - t1, 4), "秒")

temp = np.empty_like(X)
res2 = np.empty_like(X)
t1 = time.time()
np.multiply(X, X, out=res2)
np.multiply(2, X, out=temp)
np.add(res2, temp, out=res2)
np.add(res2, 1, out=res2)
t2 = time.time()
print("out参数:", round(t2 - t1, 4), "秒")
print("结果一致:", np.allclose(res1, res2))
