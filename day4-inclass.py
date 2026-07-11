import numpy as np
import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:.2f}")

orders = pd.DataFrame({
    "order_id": [f"O{number}" for number in range(1001, 1019)],
    "region": ["华东","华北","华南","华东","西南","华北","华南","华东","西南","华北","华东","华南","西南","华东","华北","华南","华东","西南"],
    "product": ["机械键盘","无线鼠标","显示器","扩展坞","机械键盘","显示器","无线鼠标","显示器","扩展坞","机械键盘","无线鼠标","扩展坞","显示器","机械键盘","扩展坞","显示器","无线鼠标","机械键盘"],
    "category": ["外设","外设","显示设备","配件","外设","显示设备","外设","显示设备","配件","外设","外设","配件","显示设备","外设","配件","显示设备","外设","外设"],
    "quantity": [2,3,1,4,5,2,6,1,3,2,8,2,1,3,5,2,4,6],
    "unit_price": [289,129,1299,399,289,1299,129,1299,399,289,129,399,1299,289,399,1299,129,289],
    "member_level": ["金卡","普通","银卡","金卡","银卡","普通","金卡","银卡","普通","金卡","银卡","金卡","普通","银卡","金卡","金卡","普通","银卡"],
    "coupon_rate": [0.05,0.00,0.08,0.10,0.05,0.00,0.12,0.05,0.00,0.08,0.10,0.05,0.00,0.12,0.05,0.08,0.00,0.10],
    "salesperson": ["小林","小周","小陈","小林","小赵","小周","小陈","小林","小赵","小周","小林","小陈","小赵","小林","小周","小陈","小林","小赵"]
})

print("Pandas 课堂作业：电商订单经营分析挑战")

print()

print("任务1：快速理解数据")

print("1.1 行数列数:", orders.shape)
print("列名:", list(orders.columns))

region_col = orders["region"]
print("1.2 单列类型:", type(region_col))
subset = orders[["order_id", "product", "quantity"]]
print("三列类型:", type(subset))

print("1.3 iloc 第4~8行，前4列:")
print(orders.iloc[3:8, :4])

print("1.4 loc 华东订单:")
print(orders.loc[orders["region"] == "华东", ["order_id", "product", "member_level"]])

print("1.5 loc基于标签名筛选，列顺序变了也不影响；iloc依赖整数位置，数据一变动就容易错。")


print()

print("任务2：构造订单结算指标")

analysis = orders.copy()

analysis["gross_amount"] = analysis["quantity"] * analysis["unit_price"]
analysis["member_discount"] = np.where(
    analysis["member_level"] == "金卡", 0.10,
    np.where(analysis["member_level"] == "银卡", 0.05, 0.00)
)
analysis["payable_amount"] = analysis["gross_amount"] * (1 - analysis["member_discount"]) * (1 - analysis["coupon_rate"])
analysis["shipping_fee"] = np.where(analysis["payable_amount"] >= 1000, 0, 20)
analysis["final_amount"] = analysis["payable_amount"] + analysis["shipping_fee"]

amount_cols = ["gross_amount", "payable_amount", "final_amount"]
analysis[amount_cols] = analysis[amount_cols].round(2)

print(analysis[["order_id", "gross_amount", "member_discount", "payable_amount", "shipping_fee", "final_amount"]].head(8))

print()
print("任务3：复杂条件筛选")

cond1 = analysis["region"].isin(["华东", "华南"])
cond2 = analysis["final_amount"] >= 700
cond3 = (analysis["quantity"] >= 2) | (analysis["member_level"] == "金卡")

mask = cond1 & cond2 & cond3
result = analysis.loc[mask, ["order_id", "region", "product", "quantity", "member_level", "final_amount"]]
result = result.sort_values("final_amount", ascending=False)
print(result)

print("注: & | 两边加括号是因为比较运算符优先级更高，不加会先算 cond1 & final_amount 再 >=700，逻辑就错了。")

print()
print("任务4：封装可复用处理函数")

def add_order_level(df):
    new_df = df.copy()
    new_df["order_level"] = np.where(
        new_df["final_amount"] >= 2000, "战略订单",
        np.where(new_df["final_amount"] >= 1000, "重点订单", "普通订单")
    )
    return new_df

leveled = analysis.pipe(add_order_level)
print(leveled["order_level"].value_counts())

print()
print("任务5：一条链完成经营汇总")

region_report = (analysis
    .pipe(add_order_level)
    .query("final_amount >= 500")
    .groupby(["region", "order_level"])
    .agg(
        order_count=("order_id", "count"),
        quantity_sum=("quantity", "sum"),
        revenue_sum=("final_amount", "sum"),
        revenue_mean=("final_amount", "mean")
    )
    .sort_values("revenue_sum", ascending=False)
)
print(region_report)

print()
print("任务6：经营诊断与表达")

sales_total = analysis.groupby("salesperson")["final_amount"].sum()
top_name = sales_total.idxmax()
top_total = sales_total.max()
print(f"1. 销售冠军: {top_name}，总成交 {top_total:.2f}")

sub = analysis[analysis["salesperson"] == top_name]
region_total = sub.groupby("region")["final_amount"].sum()
core_region = region_total.idxmax()
core_amount = region_total.max()
print(f"2. {top_name} 成交最高的地区: {core_region}（{core_amount:.2f}）")
print(f"3. {core_region} 占 {top_name} 总成交的比例: {core_amount / top_total:.1%}")

print(f"业务结论：{top_name} 全部订单集中在{core_region}，区域集中度过高，可尝试拓展其他市场分散风险。")
