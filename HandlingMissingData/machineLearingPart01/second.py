import pandas  as pd 
from sklearn.preprocessing import LabelEncoder
df = pd.read_csv("ml_practice_data.csv")
print(df)
df_label = df.copy()

le = LabelEncoder()
df_label['Gender Encoder']  = le.fit_transform(df_label['Gender'])
df_label['Pass Encoder']  = le.fit_transform(df_label['Pass'])

print("Label  Encoded Data")
print(df_label[['Name','Gender','Gender Encoder','Pass','Pass Encoder']])
# df_encoded =  pd.get_dummies(df, columns= ['City']) // this for boolean number.
df_encoded = pd.get_dummies(df , columns=['City'], dtype= int) # this for change into binary  number 
print("Label  Encoded Data")
print(df_encoded)


