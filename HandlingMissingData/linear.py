import  pandas as dp 

time = {
    'time' : [1,2,3,4,5],
    'value' : [12,None,23,45,None]
    }

df = dp.DataFrame(time)

print(df)

df['value'] = df['value'].interpolate(method='linear')

print(df)