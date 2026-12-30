import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle

np.random.seed(0)
X = np.random.rand(1000, 9) * 100
y = []
for i in X:
    if i[0] > 70 and i[4] > 60:
        y.append(2)
    elif i[0] > 40:
        y.append(1)
    else:
        y.append(0)

model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

with open('model.pkl','wb') as f:
    pickle.dump(model, f)

print("Model ban gaya!")
