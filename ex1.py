import numpy as np
np.set_printoptions(precision=4, suppress=True)

print("练习 1：数组创建与形状操作")
arr = np.random.randint(0, 10, size=(3, 4))
print(f"原始数组 arr（形状 {arr.shape}）:")
print(arr)
reshaped_arr = arr.reshape(4, 3).T
print(f"\n重塑为 (4,3) 再转置后的形状: {reshaped_arr.shape}")
print(reshaped_arr)
filtered_arr = arr[arr > 5]
print(f"\n数组中大于 5 的元素（共 {len(filtered_arr)} 个）:")
print(filtered_arr)
