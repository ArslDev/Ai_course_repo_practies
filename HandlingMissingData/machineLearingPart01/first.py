import  pandas as pd 



data = {
    'name': [
        'arslan','raza',None,'sana','razia','imtiaz','zain',None,'ali','ahmed',
        'saad','usman','hamza','bilal',None,'kashif','danish','owais','faizan','talha',
        'noman','asif','farhan',None,'adnan','shahzaib','mubashir','waleed','affan','haris',
        'anum','ayesha','fatima','hiba','iqra',None,'zara','noor','sadia','maryam',
        'saba','kinza',None,'eman','hira','anam','mehak','bisma','rabia','neha',
        'junaid','shoaib','yasir','aqib','arsal','rehan',None,'taha','saqib','ammar',
        'huzaifa','zeeshan','rizwan','kamran','aslam',None,'imran','shahid','naveed','faisal',
        'farooq','rafiq','tariq','shakeel','younis','zubair','sameer','danial','abrar','sohail',
        'munir','irshad','tanveer','pervez','nadeem','shoaib2','amir',None,'moiz','ibrahim'
    ],

    'salary': [
        25000,30000,28000,None,27000,35000,40000,45000,None,36000,
        42000,39000,None,37000,46000,48000,50000,52000,54000,None,
        58000,60000,62000,64000,66000,68000,None,72000,74000,76000,
        78000,None,82000,84000,86000,88000,90000,92000,None,96000,
        98000,100000,102000,None,106000,108000,110000,112000,114000,116000,
        None,120000,122000,124000,126000,128000,130000,132000,None,136000,
        138000,140000,None,144000,146000,148000,150000,None,154000,156000,
        158000,160000,162000,None,166000,168000,170000,172000,174000,None,
        178000,180000,182000,184000,None,188000,190000,192000,194000,196000
    ],

    'age': [
        22,25,None,26,23,28,30,None,29,27,
        31,33,34,None,36,37,38,39,40,None,
        42,43,None,45,46,47,48,49,50,51,
        21,22,23,None,25,26,27,28,None,30,
        31,32,33,34,None,36,37,38,39,40,
        41,None,43,44,45,46,None,48,49,50,
        26,27,None,29,30,31,32,None,34,35,
        36,37,38,39,None,41,42,43,44,45,
        None,24,25,26,27,28,29,None,31,32
    ]
}


df = pd.DataFrame(data)
print("------ Data Missing values details !-----")
print(df.isnull().sum())
df_dropna = df.dropna()
print("------ After Dropna Data Missing values details !-----")
print(df_dropna)
df['age'].fillna(df['age'].mean() , inplace=True)
df['salary'].fillna(df['salary'].mean() , inplace=True)
df['name'].fillna('Unknow' , inplace=True)
print("------ After filling Data Missing values details !-----")
print(df)
print(df.isnull().mean() * 100)