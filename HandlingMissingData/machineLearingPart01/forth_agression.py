from sklearn.linear_model import LinearRegression 
import pandas as pd 

df = pd.DataFrame({
    'hours' : [1,2,3,4,5],
    'marks' : [45,60,70,85,90]

})
X =df[['hours']]
Y = df['marks5']


model = LinearRegression()

model.fit(X,Y)

hours = float(input("please enter your study hours :: "))

pridicted_marks = model.predict([[hours]])

print(f"according to your study hours {hours} you will score :: {pridicted_marks} ")
