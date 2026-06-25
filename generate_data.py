import pandas as pd
import numpy as np

# 固定随机种子
# 保证每次生成的数据一致
np.random.seed(42)

# 生成5000条销售记录
rows = 5000

# 产品类别
categories = [
    "电子产品",
    "办公用品",
    "家具"
]

# 销售区域
regions = [
    "华北",
    "华东",
    "华南",
    "华中"
]

# 构造数据
data = {
    # 订单ID
    "订单ID": range(1, rows + 1),

    # 随机日期
    "日期": pd.date_range(
        start="2024-01-01",
        periods=rows,
        freq="H"
    ),

    # 产品类别
    "类别": np.random.choice(
        categories,
        rows
    ),

    # 区域
    "区域": np.random.choice(
        regions,
        rows
    ),

    # 销售额
    "销售额": np.random.randint(
        100,
        5000,
        rows
    ),

    # 利润
    "利润": np.random.randint(
        -500,
        1500,
        rows
    )
}

# 转DataFrame
df = pd.DataFrame(data)

# 保存CSV
df.to_csv(
    "data/sales_data.csv",
    index=False,
    encoding="utf-8-sig"
)

print("数据生成成功！")
print(df.head())