import pandas as pd 

data = {
    'name' : ['arslan' , 'danish' , 'ali' , 'maryam' , 'hania' , 'sana' , 'raza','nouman'],
    'age' : [23,34,43,21,22,33,44,17],
    'salary' : [30000, 40000 , 50000 , 600000, 30000 , 70000, 230000, 450000],
    'performance' : [70,45,60,67,88,99,56,34]
}

df = pd.DataFrame(data)
print("------Data before bounce !-----")
print(df)

df["bounce"] = df["salary"] * 0.1

print("------Data Afters bounce !-----")
print(df)
print("------Data insert employee ID!-----")
df.insert(0, "employee Id",[101,102,103,104,105,106,107,108])
print(df.to_string(index=False))