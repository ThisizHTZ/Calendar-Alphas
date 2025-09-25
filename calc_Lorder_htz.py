from GetBSEData import getBSEData
import pandas as pd
import numpy as np
from dw_data.dw_gatha import dw

def calc_large_order_return_daily_factor(daily_df):
    """
    根据每日数据，计算超大单涨跌幅因子 (日频)
    输入:
        daily_df: DataFrame，每日数据，包含 'Date', 'Code', 'close', 'volume'
    输出:
        factor_df: DataFrame，每日每只股票一个因子
    """
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    daily_df['log_price'] = np.log(daily_df['close'].replace(0, np.nan))  # 替换零值以避免对数计算错误
    daily_df['delta_log_price'] = daily_df.groupby('Code')['log_price'].diff()

    # 分组计算
    def calc_factor_for_group(group):
        threshold = np.percentile(group['volume'].values, 99)  # 计算99百分位的成交量
        large_orders = group[group['volume'] >= threshold]  # 超大单
        factor = large_orders['delta_log_price'].sum()  # 超大单的涨跌幅之和
        return pd.Series({'factor': factor})

    # 按 Code + Date 分组
    factor_df_co = (
        daily_df
        .groupby(['Code', 'Date'])
        .apply(calc_factor_for_group)
        .reset_index()
    )

    return factor_df_co

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=1)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    
    factor_df_co = calc_large_order_return_daily_factor(daily_df)
    factor_df = factor_df_co.pivot(index="Date", columns="Code", values="factor")
    return factor_df.loc[factor_df.index >= date_s]