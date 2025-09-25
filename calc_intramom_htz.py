import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=1)[0])
    min_df = getBSEData.read_bse_1min_data(use_date_s, date_e)
    
    # 计算每分钟收益率
    min_df['pct_chg'] = min_df.groupby('Code')['close'].pct_change()
    
    # 计算滚动标准差（示例因子）
    min_df['factor'] = min_df.groupby('Code')['pct_chg'].transform(lambda x: x.rolling(30, min_periods=1).std())
    
    # 缺失值处理：将因子中的 NaN 替换为 0
    min_df['factor'] = min_df['factor'].fillna(0)
    
    # 转换为宽表格式
    factor_df = min_df.pivot_table(index="Date", columns="Code", values="factor")
    
    # 返回起始日期之后的数据
    return factor_df.loc[factor_df.index >= date_s]