
# 导入数据分析库
import pandas as pd
# 导入绘图库
import matplotlib.pyplot as plt
# 解决中文乱码
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
# 解决负号显示问题
plt.rcParams["axes.unicode_minus"] = False


# 读取销售数据
df = pd.read_csv("data/sales_data.csv")

# 查看前5行
print(df.head())

# 查看数据规模(行数和列数）
print(df.shape)

# 查看字段信息
print(df.info())


# 检查缺失值
# 查看每个字段缺失值数量
print("\n缺失值统计：")
print(df.isnull().sum())


# 检查重复数据
print("\n重复数据统计：")
print(df.duplicated().sum())


# 销售额统计分析
print("\n销售额统计：")
print(df["销售额"].describe())


# 利润统计分析
print("\n利润统计：")
print(df["利润"].describe())

# 按类别统计销售额
# 分组统计
category_sales = df.groupby("类别")["销售额"].sum()
print("\n各类别销售额：")
print(category_sales)

# 按区域统计销售额
# 查看哪个区域卖得最好
region_sales = df.groupby("区域")["销售额"].sum()
print("\n各区域销售额：")
print(region_sales)

# 按类别统计利润
# 分析哪个类别最赚钱
category_profit = df.groupby("类别")["利润"].sum()
print("\n各类别利润：")
print(category_profit)

# 找出亏损订单
# 利润小于0即为亏损
loss_orders = df[df["利润"] < 0]
print("\n亏损订单数量：")
print(len(loss_orders))

# =========================
# 销售额可视化分析
# =========================

# 按类别统计销售额
category_sales = df.groupby("类别")["销售额"].sum()

# 创建画布
# figsize=(宽,高)
plt.figure(figsize=(8, 5))

# 绘制柱状图
# x轴：类别
# y轴：销售额
category_sales.plot(kind="bar")

# 图表标题
plt.title("各类别销售额统计")

# X轴名称
plt.xlabel("类别")

# Y轴名称
plt.ylabel("销售额")

# 自动调整布局
plt.tight_layout()

# 保存图片
plt.savefig("category_sales.png")

# 显示图表
plt.show()


# =========================
# 各区域销售额统计图
# =========================

# 按区域统计销售额
region_sales = df.groupby("区域")["销售额"].sum()

# 创建画布
plt.figure(figsize=(8, 5))

# 绘制柱状图
region_sales.plot(kind="bar")

# 图表标题
plt.title("各区域销售额统计")

# X轴标题
plt.xlabel("区域")

# Y轴标题
plt.ylabel("销售额")

# 自动调整布局
plt.tight_layout()

# 保存图片
plt.savefig("region_sales.png")

# 显示图表
plt.show()

# =========================
# 各类别利润统计图
# =========================

# 按类别统计利润
category_profit = df.groupby("类别")["利润"].sum()

# 创建画布
plt.figure(figsize=(8, 5))

# 绘制柱状图
category_profit.plot(kind="bar")

# 图表标题
plt.title("各类别利润统计")

# X轴标题
plt.xlabel("类别")

# Y轴标题
plt.ylabel("利润")

# 自动调整布局
plt.tight_layout()

# 保存图片
plt.savefig("category_profit.png")

# 显示图表
plt.show()


# =====================
# 增加时间维度分析
# =====================
# 日期转换
df["日期"] = pd.to_datetime(df["日期"])

# 提取月份
df["月份"] = df["日期"].dt.month

# 每月销售额
monthly_sales = df.groupby("月份")["销售额"].sum()

print("\n每月销售额:")
print(monthly_sales)

# ==========================
# 月销售趋势分析
# ==========================

# 创建画布
plt.figure(figsize=(10, 5))

# 绘制月销售额趋势图
monthly_sales.plot(
    kind="line",
    marker="o"
)

# 设置图表标题
plt.title("Monthly Sales Trend")

# 设置坐标轴标签
plt.xlabel("Month")
plt.ylabel("Sales")

# 保存图片
plt.savefig("monthly_sales.png")

# 显示图表
plt.show()
