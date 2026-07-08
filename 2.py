import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

print("=" * 50)
print("作业2：金融数据分析实战")
print("=" * 50)

print()
print("--- 1. 股票收益率与波动率 ---")

np.random.seed(42)
days = 252

prices = np.zeros(days)
prices[0] = 100
for i in range(1, days):
    prices[i] = prices[i - 1] * (1 + np.random.randn() * 0.015)

daily_returns = np.diff(prices) / prices[:-1]
log_returns = np.log(prices[1:] / prices[:-1])

print("起始价: 100, 最终价:", round(prices[-1], 2))
print("日收益率均值:", round(np.mean(daily_returns), 6))
print("年化波动率:", round(np.std(daily_returns) * np.sqrt(252), 4))

print()
print("--- 2. 移动平均线 ---")

ma5 = np.convolve(prices, np.ones(5) / 5, mode="valid")
ma20 = np.convolve(prices, np.ones(20) / 20, mode="valid")
ma60 = np.convolve(prices, np.ones(60) / 60, mode="valid")
print("MA5 长度:", len(ma5))
print("MA20 长度:", len(ma20))
print("MA60 长度:", len(ma60))

print()
print("--- 3. 投资组合风险分析 ---")

n_stocks = 5
stock_returns = np.random.randn(days, n_stocks) * 0.02
cov_matrix = np.cov(stock_returns.T)
print("协方差矩阵:")
print(np.round(cov_matrix, 5))

weights = np.array([0.2, 0.2, 0.2, 0.2, 0.2])
portfolio_var = weights @ cov_matrix @ weights
portfolio_vol = np.sqrt(portfolio_var) * np.sqrt(252)
print("组合权重:", weights)
print("组合年化波动率:", round(portfolio_vol, 4))

risk_free = 0.03 / 252
excess = np.mean(stock_returns, axis=0) - risk_free
sharpe = excess / np.std(stock_returns, axis=0)
print("各资产夏普比率:", np.round(sharpe, 4))

print()
print("--- 4. 可视化 ---")

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

axes[0, 0].plot(prices, linewidth=1)
axes[0, 0].set_title("股价走势")
axes[0, 0].set_xlabel("交易日")
axes[0, 0].set_ylabel("价格")

axes[0, 1].plot(daily_returns, linewidth=0.5)
axes[0, 1].set_title("日收益率")
axes[0, 1].set_xlabel("交易日")

axes[1, 0].plot(prices, linewidth=1, alpha=0.3, label="股价")
axes[1, 0].plot(range(4, days), ma5, linewidth=1, label="MA5")
axes[1, 0].plot(range(19, days), ma20, linewidth=1, label="MA20")
axes[1, 0].plot(range(59, days), ma60, linewidth=1, label="MA60")
axes[1, 0].set_title("股价与移动平均线")
axes[1, 0].set_xlabel("交易日")
axes[1, 0].legend(fontsize=8)

axes[1, 1].hist(daily_returns, bins=30, edgecolor="black")
axes[1, 1].set_title("收益率分布")
axes[1, 1].set_xlabel("收益率")

plt.tight_layout()
plt.savefig(r"D:\PYTHON\111newfoud\day2\finance_analysis.png", dpi=150)
plt.close()
print("图片已保存到 day2/finance_analysis.png")
