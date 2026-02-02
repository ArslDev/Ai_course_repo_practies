import pandas as pd 

data = {
    'name' : ['arslan' , 'danish' , 'ali' , 'maryam' , 'hania' , 'sana' , 'raza','nouman'],
    'age' : [23,34,43,21,22,33,44,17],
    'salary' : [30000, 40000 , 50000 , 600000, 30000 , 70000, 230000, 450000],
    'performance' : [70,45,60,67,88,99,56,34]
}

df = pd.DataFrame(data)

# print(f" Shape of Columns :: {df.shape}")
# print(f" names of Columns :: {df.columns}")
# print(df)
print("Single data set of Data !")
name = df['name']
print(name)
print("Subset of data set ! ")
subset = df[['name','salary','age']]
print(subset)
