import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data_frame = pd.read_csv("dataset.csv")

print(data_frame.info())

print("\n[DATA CLEARNING]\n\n")

#remove unnecessary columns
data_frame = data_frame.drop(columns = ['recorder', 'supervisior', 'date',  'ring', 'place', 'df', 'year' ])

data_frame = data_frame.drop(columns = ['species.sci'])

#remove null values from dataset
data_frame = data_frame.dropna(subset=["ticks", "tarsus.length", "body.mass", "wing.length", "P8", "ticks"])

# threshold on age
data_frame = data_frame[(data_frame['age'] > 4)]
print(data_frame)
print(data_frame.info())
#print(data_frame.describe())
#print(data_frame.nunique())
#print(data_frame.sort_values(by="ticks", ascending=False).head(20))
#print(data_frame.corr())
#print(data_frame.groupby("ticks").mean())
sns.heatmap(data_frame.corr(), annot = True)
plt.show()
