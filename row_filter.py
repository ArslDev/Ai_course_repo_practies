import pandas as pd 

data = {
    'name' : ['arslan' , 'danish' , 'ali' , 'maryam' , 'hania' , 'sana' , 'raza','nouman'],
    'age' : [23,34,43,21,22,33,44,17],
    'salary' : [30000, 40000 , 50000 , 600000, 30000 , 70000, 230000, 450000],
    'performance' : [70,45,60,67,88,99,56,34]
}

df = pd.DataFrame(data)

high_salary = df[df["salary"] > 40000]
print("High Salary of employee!")

print(high_salary)

print(" filtering higher salary and age !")

salaryAndAge = df[(df["salary"] > 40000) & (df["age"] > 27) ]
print(salaryAndAge)

OR_condition = df[(df["age"] > 28) | (df['salary'] > 55000)]

print(" OR condition program !")

print(OR_condition)