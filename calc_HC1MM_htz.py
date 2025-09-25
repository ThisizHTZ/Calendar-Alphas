import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])  # 确保这里是122天
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    daily_df.index = pd.to_datetime(daily_df.index)

    required_columns = ['high', 'close', 'money']
    if not all(col in daily_df.columns for col in required_columns):
        raise ValueError(f"数据框中缺少必要的列：{', '.join(required_columns)}")

    # 计算因子，使用 groupby 按股票代码分组
    daily_df['factor'] = daily_df.groupby('Code').apply(
        lambda x: (x['high'] / x['close'] - 1) * (x['money'] / 1e8)
    ).reset_index(level=0, drop=True)

    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]