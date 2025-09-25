import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    grouped = daily_df.groupby('Code')['close']
    d_masks = (grouped.transform(lambda x: x.pct_change() <= 0)).astype(int).replace(np.inf, np.nan).fillna(0)
    cstd = grouped.transform(lambda x: x.pct_change().rolling(window=22).std()).replace(np.inf, np.nan).fillna(0)

    # 综合因子：因子1与因子2的乘积
    df_factor = d_masks * cstd

    daily_df['factor'] = df_factor
    factor_df = daily_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]