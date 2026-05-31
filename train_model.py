import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

data = {

    'glucose': [90, 150, 85, 170, 95],
    'haemoglobin': [14, 13, 10, 15, 11],
    'cholesterol': [180, 220, 170, 250, 190],

    'result': [
        'Healthy',
        'Diabetes Risk',
        'Anemia Risk',
        'Heart Risk',
        'Anemia Risk'
    ]
}

df = pd.DataFrame(data)

X = df[['glucose', 'haemoglobin', 'cholesterol']]

y = df['result']

model = DecisionTreeClassifier()

model.fit(X, y)

joblib.dump(model, 'model.pkl')

print("Model Trained Successfully")