import pandas as pd

# sample data
data = {
    "Name": ["Ali", "Ahmed", "Sara"],
    "Age": [20, 22, 21],
    "City": ["Lahore", "Karachi", "Islamabad"]
}

df = pd.DataFrame(data)

# save to excel
df.to_excel("output.xlsx", index=False)
print(df.info())
