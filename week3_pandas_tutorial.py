import pandas as pd
import seaborn as sns
df = sns.load_dataset('tips')
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())
df[['total_bill', 'tip', 'day', 'time']].head()
df.iloc[0]
df.iloc[10:20]
df.loc[0:5, ['total_bill', 'tip']]
df[df['day'] == 'Sun']
df[(df['day'] == 'Sun') & (df['total_bill'] > 20)]
df.query("day == 'Sun' and total_bill > 20")
df.describe()
df.groupby('day')['tip'].mean()
df.groupby('sex')[['total_bill', 'tip']].mean()
df = sns.load_dataset('titanic')
print(df.head())
df.isna().sum()
df['age'] = df['age'].fillna(df['age'].median())
df.groupby('sex')['survived'].mean()

