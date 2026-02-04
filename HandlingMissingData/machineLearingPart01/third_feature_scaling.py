import pandas as pd
from sklearn.preprocessing import StandardScaler , MinMaxScaler
from sklearn.model_selection import train_test_split

data = {
    'study' : [1,2,3,4],
    'score' : [30,55,60,80]
}

df = pd.DataFrame(data)
stand_scaler = StandardScaler()
stand_scaled = stand_scaler.fit_transform(df)


print("Standant Scaler output!")
print(pd.DataFrame(stand_scaled , columns=['study' , 'score']))
#--------------------MIN & MAX -----------
minmax_scaler = MinMaxScaler()
min_scaled = minmax_scaler.fit_transform(df)

print(" MinMax Scale output !")

print(pd.DataFrame(min_scaled , columns=['study', 'score']))

