import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

data_path = r"D:\PYTHON\111newfoud\day4homework\PRSA_data_2010.1.1-2014.12.31.csv"
df = pd.read_csv(data_path)

print("作业2：空气质量数据分析与可视化")
print("数据来源：UCI Beijing PM2.5 Data Set")
print()
print("原始数据预览:")
print(df.head(10))
print()
print("基本信息:", df.shape)
print("列名:", list(df.columns))
print()

df = df.drop(columns=["No"], errors="ignore")

df["pm2.5"] = pd.to_numeric(df["pm2.5"], errors="coerce")
df["pm2.5"] = df["pm2.5"].fillna(df["pm2.5"].median())

df["date"] = pd.to_datetime(df[["year", "month", "day", "hour"]])
df["month_num"] = df["date"].dt.month
df["season"] = df["month_num"].apply(lambda m: "春" if 3<=m<=5 else "夏" if 6<=m<=8 else "秋" if 9<=m<=11 else "冬")

print(f"清洗后行数: {len(df)}, pm2.5缺失值: {df['pm2.5'].isnull().sum()}")
print()

print("--- PM2.5 统计指标 ---")
print(df["pm2.5"].describe().round(2))
print()

print("--- 污染物与气象因子相关性 ---")
num_cols = ["pm2.5", "DEWP", "TEMP", "PRES", "Iws"]
corr = df[num_cols].corr().round(2)
print(corr)
print()

print("--- 各季节PM2.5均值 ---")
season_avg = df.groupby("season")["pm2.5"].mean().round(2)
print(season_avg)
print()

print("--- 风向分布 ---")
print(df["cbwd"].value_counts())
print()

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

monthly = df.groupby(["year", "month_num"])["pm2.5"].mean().reset_index()
monthly["label"] = monthly["year"].astype(str) + "-" + monthly["month_num"].astype(str)
axes[0, 0].plot(range(len(monthly)), monthly["pm2.5"], linewidth=1, color="#e74c3c")
axes[0, 0].set_title("PM2.5 月均值趋势")
axes[0, 0].set_xlabel("月份序号")
axes[0, 0].set_ylabel("ug/m3")

colors = ["#3498db", "#2ecc71", "#e67e22", "#95a5a6"]
axes[0, 1].bar(season_avg.index, season_avg.values, color=colors)
axes[0, 1].set_title("各季节PM2.5均值")
axes[0, 1].set_ylabel("ug/m3")

sample = df.sample(2000, random_state=42) if len(df) > 2000 else df
axes[1, 0].scatter(sample["TEMP"], sample["pm2.5"], alpha=0.3, s=5, color="#2c3e50")
axes[1, 0].set_title("PM2.5 与温度关系")
axes[1, 0].set_xlabel("温度 (℃)")
axes[1, 0].set_ylabel("PM2.5 (ug/m3)")

im = axes[1, 1].imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
axes[1, 1].set_xticks(range(len(num_cols)))
axes[1, 1].set_xticklabels(num_cols, rotation=45)
axes[1, 1].set_yticks(range(len(num_cols)))
axes[1, 1].set_yticklabels(num_cols)
axes[1, 1].set_title("变量相关性热力图")
plt.colorbar(im, ax=axes[1, 1], shrink=0.8)

for i in range(len(num_cols)):
    for j in range(len(num_cols)):
        axes[1, 1].text(j, i, corr.iloc[i, j], ha="center", va="center", fontsize=8)

plt.tight_layout()
plt.savefig(r"D:\PYTHON\111newfoud\day4homework\air_quality.png", dpi=150)
plt.close()
print("图表已保存到 day4homework/air_quality.png")
