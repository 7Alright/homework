import numpy as np
import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:.2f}")

df = pd.read_csv(r"D:\PYTHON\111newfoud\day4homework\Titanic-Dataset.csv")

print("作业1：数据清洗与预处理")
print("数据来源：Kaggle Titanic Dataset")
print()
print("原始数据预览:")
print()
print("形状:", df.shape)

print()
print("--- 缺失值统计 ---")
print(df.isnull().sum())

print()
print("--- 缺失值处理 ---")

df2 = df.copy()

df2["Age"] = df2["Age"].fillna(df2["Age"].median())

df2["Embarked"] = df2["Embarked"].fillna(df2["Embarked"].mode()[0])

df2 = df2.drop(columns=["Cabin"])

print("处理后缺失值:")
print(df2.isnull().sum())

print()
print("--- 异常值检查 ---")
print("Fare 统计:")
print(df2["Fare"].describe())
fare_high = df2[df2["Fare"] > 300]
print(f"Fare > 300 的记录数: {len(fare_high)}")
print(fare_high[["Name", "Fare", "Pclass"]])
print("注: 高票价对应头等舱，属于合理业务数据，不做删除。")

print()
print("--- 去重 ---")
dup_count = df2.duplicated().sum()
print(f"完全重复行数: {dup_count}")
df2 = df2.drop_duplicates()
print(f"去重后行数: {len(df2)}")

print()
print("--- 格式标准化 ---")

df2["Sex"] = df2["Sex"].str.lower()

df2["FamilySize"] = df2["SibSp"] + df2["Parch"] + 1

df2["Pclass"] = df2["Pclass"].astype("category")

print("Sex 分布:", dict(df2["Sex"].value_counts()))
print("Pclass 类型:", df2["Pclass"].dtype)
print("FamilySize 统计:", df2["FamilySize"].describe().round(2).to_dict())

print()
print("清洗后数据预览:")
print(df2.head(8))
print()
print("清洗完成！")
