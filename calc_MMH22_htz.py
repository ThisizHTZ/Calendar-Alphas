import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw
def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    required_columns = ['Date', 'Code', 'money']
    if not all(col in daily_df.columns for col in required_columns):
        raise ValueError(f"数据中缺少必要的列：{', '.join(required_columns)}")

    # 计算新因子：资金流入与过去22天最大资金流入的比率
    daily_df['factor_money'] = (daily_df['money'] / daily_df['money'].rolling(22).max() - 1).replace(np.inf, np.nan).fillna(0)

    # 创建因子数据框
    factor_df = daily_df[['Date', 'Code', 'factor_money']].pivot_table(
        index='Date', columns='Code', values='factor_money'
    )
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]