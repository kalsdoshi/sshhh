import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Load
df = pd.read_csv('file.csv')

# 2. Explore
print(df.shape); df.info(); print(df.describe()); print(df.isnull().sum())
sns.heatmap(df.corr(), annot=True); plt.show()

# 3. Clean
df = df.drop(columns=['id'])

# 4. Split
X = df.drop(columns='target'); y = df['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

# 5. Scale (fit on train only)
sc = StandardScaler(); X_train = sc.fit_transform(X_train); X_test = sc.transform(X_test)

# 6. Train
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)

# 7. Evaluate (y_true first, then y_pred)
y_pred = model.predict(X_test)
print(accuracy_score(y_test, y_pred)); print(confusion_matrix(y_test, y_pred)); print(classification_report(y_test, y_pred))
