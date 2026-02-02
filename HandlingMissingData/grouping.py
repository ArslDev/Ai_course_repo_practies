import  pandas as pd 

data = {
    'name': [
        'arslan','raza','alina','sana','razia','imtiaz','zain','hassan','ali','ahmed',
        'saad','usman','hamza','bilal','fahad','kashif','danish','owais','faizan','talha',
        'noman','asif','farhan','irfan','adnan','shahzaib','mubashir','waleed','affan','haris',
        'anum','ayesha','fatima','hiba','iqra','laiba','zara','noor','sadia','maryam',
        'saba','kinza','sidra','eman','hira','anam','mehak','bisma','rabia','neha',
        'junaid','shoaib','yasir','aqib','arsal','rehan','salman','taha','saqib','ammar',
        'huzaifa','zeeshan','rizwan','kamran','aslam','nasir','imran','shahid','naveed','faisal',
        'farooq','rafiq','tariq','shakeel','younis','zubair','sameer','danial','abrar','sohail',
        'munir','irshad','tanveer','pervez','nadeem','shoaib2','amir','jawad','moiz','ibrahim'
    ],
    'salary': [
        25000,30000,28000,32000,27000,35000,40000,45000,38000,36000,
        42000,39000,41000,37000,46000,48000,50000,52000,54000,56000,
        58000,60000,62000,64000,66000,68000,70000,72000,74000,76000,
        78000,80000,82000,84000,86000,88000,90000,92000,94000,96000,
        98000,100000,102000,104000,106000,108000,110000,112000,114000,116000,
        118000,120000,122000,124000,126000,128000,130000,132000,134000,136000,
        138000,140000,142000,144000,146000,148000,150000,152000,154000,156000,
        158000,160000,162000,164000,166000,168000,170000,172000,174000,176000,
        178000,180000,182000,184000,186000,188000,190000,192000,194000,196000
    ],
    'age': [
        22,25,24,26,23,28,30,32,29,27,
        31,33,34,35,36,37,38,39,40,41,
        42,43,44,45,46,47,48,49,50,51,
        21,22,23,24,25,26,27,28,29,30,
        31,32,33,34,35,36,37,38,39,40,
        41,42,43,44,45,46,47,48,49,50,
        26,27,28,29,30,31,32,33,34,35,
        36,37,38,39,40,41,42,43,44,45,
        23,24,25,26,27,28,29,30,31,32
    ]
}


df = pd.DataFrame(data)

grouped  = df.groupby(["age", "name"])["salary"].sum()

print(" Group of  Age and Salary !")

print(grouped)

