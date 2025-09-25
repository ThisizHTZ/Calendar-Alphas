from GetBSEData import getBSEData
import pandas as pd
import numpy as np
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    if daily_df is None or daily_df.empty:
        raise ValueError("读取的数据为空，请检查日期范围或者数据源")

    # 确保必要列存在
    required_columns = ['close', 'Code', 'Date']
    if not all(col in daily_df.columns for col in required_columns):
        raise ValueError("数据框中缺少必要的列，请检查数据源")
        
    # 计算因子
    def calculate_factor(group):
        # 1. 计算每日收益率
        daily_return = group / group.pct_change() - 1
        
        # 2. 计算过去 122 天的滚动标准差
        rolling_std = daily_return.rolling(122).std()
        
        # 3. 填充 NaN 值为 0
        return rolling_std.fillna(0)

    # 使用 groupby 按 Code 分组并计算因子
    daily_df['factor'] = daily_df.groupby('Code')['close'].transform(calculate_factor)

    # 创建因子数据框
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")

    # 返回指定日期范围内的因子
    return factor_df[factor_df.index >= date_s]