import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# 1. Load
df = pd.read_csv('data.csv')
print(df.shape)
df.info()

# 2. Clean
df = df.drop(columns=['id', 'Unnamed: 32'])          # id = identifier, Unnamed: 32 = all NaN
df = pd.get_dummies(df, drop_first=True, dtype=int)   # diagnosis -> diagnosis_M (1 = malignant)
print(df['diagnosis_M'].value_counts())               # 357 benign, 212 malignant

# 3. Explore
plt.figure(figsize=(16, 10))
sns.heatmap(df.corr(), cmap='coolwarm')
plt.show()

# 4. Split
X = df.drop(columns='diagnosis_M')
y = df['diagnosis_M']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

# 5. Scale (fit on train only)
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# 6. Train
model = LogisticRegression(random_state=0)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# 7. Evaluate
results = pd.DataFrame([['Logistic Regression',
                         accuracy_score(y_test, y_pred), f1_score(y_test, y_pred),
                         precision_score(y_test, y_pred), recall_score(y_test, y_pred)]],
                       columns=['Model', 'Accuracy', 'F1', 'Precision', 'Recall'])
print(results)
print(confusion_matrix(y_test, y_pred))
