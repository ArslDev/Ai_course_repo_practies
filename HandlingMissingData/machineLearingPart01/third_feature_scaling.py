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

X = df[['study']]
Y = df[['score']]

X_train , X_test , Y_train , Y_test = train_test_split(X,Y , test_size=0.2 , random_state=42)

print(" X Train Data")
print(X_train)
print(" X Test Data")
print(X_test)

print("Y Train Data")
print(Y_train)
print("Y Test Data")
print(Y_test)





