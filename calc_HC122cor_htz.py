import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    # 确保索引是日期格式
    daily_df.index = pd.to_datetime(daily_df.index)

    # 检查必要列是否存在
    if 'high' not in daily_df or 'close' not in daily_df:
        raise ValueError("数据框中缺少必要的列：'high' 或 'close'")

    # 计算每日收益率
    daily_df['h'] = daily_df.groupby('Code')['high'].pct_change()
    daily_df['c'] = daily_df.groupby('Code')['close'].pct_change()

    # 计算因子（22日相关性）
    def calculate_rolling_corr(group):
        if len(group) >= 122:  # 确保数据长度足够
            return group['h'].rolling(window=122).corr(group['c'])
        else:
            return pd.Series(index=group.index)  # 返回空的 Series

    rolling_corr = daily_df.groupby('Code').apply(calculate_rolling_corr)
    daily_df['factor'] = rolling_corr.reset_index(level=0, drop=True).fillna(0)
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]