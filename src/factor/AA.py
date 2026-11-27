import pandas as pd
path ='/home/newt/quant_project/data/crypto/raw/spot/BTCUSDT/month=2017-08.parquet'
df = pd.read_parquet(path)
print(df.head())