import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier as xgb
from sklearn.metrics import accuracy_score,confusion_matrix
#Task 1: Create DataFrame
data={'Study Hours':[2,5,8,6,1,9,4,3],
      'Attendance':[60,75,90,80,50,95,70,65],
      'Assignments':[4,7,9,8,3,10,6,5],
      'Internal Marks':[45,65,88,72,35,92,58,50],
      'Grade':['C','B','A','B','C','A','B','C']}
df=pd.DataFrame(data)
print(df)

#Task 2: Encode Target Variable
le=LabelEncoder()
df['Grade']=le.fit_transform(df['Grade'])

#Task 3: Train XGBoost Classifier
x=df.drop(columns='Grade',axis=1)
y=df['Grade']
x_train,x_val,y_train,y_val=train_test_split(x,y,train_size=0.7,test_size=0.3,random_state=42)
model=xgb()
model.fit(x_train,y_train)
y_pred1=model.predict(x_val)
print('accuracy:',accuracy_score(y_val,y_pred1))
print('confusion matrix')
print(confusion_matrix(y_val,y_pred1))
#Task 4: Predict Student Grade
y_pred2=model.predict([[7,85,8,80]])
print(y_pred2)