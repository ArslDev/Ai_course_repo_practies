import pandas as pd 
data = {
    'name' : ['arslan' , None , 'ali' , 'maryam' , 'hania' , 'sana' , 'raza','nouman'],
    'age' : [23,None,43,21,22,33,44,17],
    'salary' : [30000, None , 50000 , 600000, 30000 , 70000, 230000, 450000],
    'performance' : [70,None,60,67,88,99,56,34]
}

df = pd.DataFrame(data)

print(df)

# df.fillna("null" , inplace=True)
df["age"].fillna(df['age'].mean(), inplace=True)

print(df)