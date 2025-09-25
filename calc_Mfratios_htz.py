import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s: str, date_e: str) -> pd.DataFrame:
    # 1. 交易日对齐
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])

    # 2. 读取资金流向数据
    moneyflow_df = getBSEData.get_bse_money_flow_data(use_date_s, date_e)

    # 3. 计算因子：net_pct_s / 22 日均值
    moneyflow_df['factor'] = (
        moneyflow_df.groupby('Code')['net_pct_s']
                    .transform(lambda x: x / x.rolling(22).mean())
                    .replace([np.inf, -np.inf], np.nan)
                    .fillna(0)
    )

    # 4. pivot 成面板并裁剪日期
    factor_df = (
        moneyflow_df.pivot_table(index='Date', columns='Code', values='factor')
                    .loc[date_s:date_e]
    )
    return factor_df