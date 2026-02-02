import pandas as pd 
 
df_region = pd.DataFrame({
  'customer' : [101,102,103,104,105],
  'name' : ['arslan' , 'nuoman' , 'ibrahim' , 'bilal' , 'yasir']
 })

df_region1 = pd.DataFrame({
  'customer' : [106,107,108,100,115],
  'name' : ['sania' , 'hania' , 'manoor' , 'yeman' , 'sana']
 })

df_con = pd.concat([df_region, df_region1] , axis=0)

print(" concetination  mergin !")

print(df_con)