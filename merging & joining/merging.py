import pandas as pd 

df_costumer =  pd.DataFrame({
    'customer ID' : [101, 102 ,103, 106],
    'name' : ['arslan' , 'ibrahim' , 'danish', 'yasir']
})

df_sales =  pd.DataFrame({
    'customer ID' : [101, 102 ,103, 109],
    'sales' : [230, 340, 345, 340]
})

df_merg = pd.merge(df_costumer, df_sales , on="customer ID" , how='outer')

print(" merg joining !")

print(df_merg)