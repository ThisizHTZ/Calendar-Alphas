import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    """
    计算因子值：122天的价格变化率。
    """
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    # 计算因子：122天的价格变化率
    daily_df['factor'] = daily_df.groupby('Code')['close'].transform(lambda x: (x - x.shift(122)) / x.shift(122))
    factor_df = daily_df.pivot(index="Date", columns="Code", values="factor")
    return factor_df.loc[factor_df.index >= date_s]