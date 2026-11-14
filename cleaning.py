import pandas as pd

data_frame = pd.read_csv("dataset.csv")

print(data_frame)


print("\n[DATA CLEARNING]\n\n")

#remove unnecessary columns
data_frame = data_frame.drop(columns = ['recorder', 'supervisior'])

#remove NaN from "ticks" column
data_frame = data_frame.dropna(subset=["ticks"])

print(data_frame.info())
print(data_frame)
