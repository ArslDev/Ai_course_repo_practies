import pandas as pd 
from sklearn.linear_model  import LogisticRegression

data = {
    'hours' : [1,2,3,4,5],
    'result': [0,0,1,1,1]
}

df = pd.DataFrame(data)

X = df[['hours']]
Y = df[['result']]

model = LogisticRegression()
model.fit(X,Y)

hours = float(input("please enter a hour for study :: "))

predict_result = model.predict([[hours]])[0]

if predict_result == 1:
    print(f"based on your hours :: {hours} so  your will be Pass the Exam.")
else:
    print(f"based on your hours :: {hours} so  your will be Fail the Exam.")