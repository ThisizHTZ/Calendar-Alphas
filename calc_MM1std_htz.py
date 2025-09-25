import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])  # 确保窗口期足够
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    required_columns = ['close', 'low', 'money', 'Code', 'Date']
    if not all(col in daily_df.columns for col in required_columns):
        raise ValueError("数据框中缺少必要的列，请检查数据源")

    # 获取资金流入数据并确保是 DataFrame
    daily_data_money = daily_df.pivot(index='Date', columns='Code', values='money')

    # 计算资金流入的变化率
    money_change_rate = daily_data_money.pct_change()
    factor_df = money_change_rate.rolling(22).std().replace(np.inf, np.nan).fillna(0)
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]