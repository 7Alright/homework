import numpy as np

print("=" * 50)
print("练习2：金融数据分析实战")
print("=" * 50)

# 任务1：对数收益率
print()
print("任务1：股票收益率计算")
prices = np.array([100, 102, 105, 103, 107])
print("股价:", prices)

returns1 = np.log(prices[1:] / prices[:-1])
returns2 = np.diff(np.log(prices))
print("对数收益率:", returns1)
print("用np.diff结果一样:", returns2)
print("一致:", np.allclose(returns1, returns2))

# 任务2：移动平均线
print()
print("任务2：移动平均线")
np.random.seed(42)
days = 100
prices_ma = 100 + np.cumsum(np.random.randn(days))

ma5 = np.convolve(prices_ma, np.ones(5)/5, mode='valid')
ma20 = np.convolve(prices_ma, np.ones(20)/20, mode='valid')

print("MA5前5个:", ma5[:5])
print("MA20前5个:", ma20[:5])
print("验证MA5[0]:", round(ma5[0], 4), "等于mean前5天:", round(np.mean(prices_ma[:5]), 4))

# 任务3：风险分析
print()
print("任务3：风险分析")
np.random.seed(42)
n_stocks = 1000
n_days = 252
daily_returns = np.random.randn(n_stocks, n_days) * 0.02 + 0.0005
print("数据形状:", daily_returns.shape)

volatility = np.std(daily_returns, axis=1) * np.sqrt(252)
print("前5支年化波动率:", volatility[:5])
print("波动率范围:", round(volatility.min(), 4), "~", round(volatility.max(), 4))

sample = daily_returns[:50]
corr = np.corrcoef(sample)
print("相关系数矩阵形状:", corr.shape)
print("范围:", round(corr.min(), 4), "~", round(corr.max(), 4))
np.fill_diagonal(corr, 0)
max_idx = np.unravel_index(np.argmax(corr), corr.shape)
print("相关性最高的两只:", max_idx[0], max_idx[1], "系数:", round(corr[max_idx], 4))
