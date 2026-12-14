import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Load + drop 3 columns
df = pd.read_csv('heart-1.csv')
df = df.drop(['oldpeak', 'slp', 'thall'], axis=1)
print(df.shape, df.isnull().sum().sum())

# 2. Explore
sns.heatmap(df.corr(), annot=True, fmt='.1f')
plt.show()
sns.countplot(x='cp', data=df)       # 0 typical, 1 atypical, 2 non-anginal, 3 asymptomatic
plt.show()
sns.histplot(df['chol'], kde=True)
plt.show()

# 3. Split, then scale X only (never the target)
X = df.drop(columns='output')
y = df['output']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=101)
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# 4. Pick k for KNN with the error-rate plot
error_rate = []
for k in range(1, 40):
    knn = KNeighborsClassifier(n_neighbors=k).fit(X_train, y_train)
    error_rate.append(np.mean(knn.predict(X_test) != y_test))
plt.plot(range(1, 40), error_rate, 'o--')
plt.xlabel('K'); plt.ylabel('Error rate')
plt.show()

# 5. Train 5 models and compare
models = {'Logistic Regression': LogisticRegression(),
          'Decision Tree': DecisionTreeClassifier(random_state=0),
          'Random Forest': RandomForestClassifier(random_state=0),
          'KNN (k=12)': KNeighborsClassifier(n_neighbors=12),
          'SVM': SVC()}
rows = []
for name, m in models.items():
    m.fit(X_train, y_train)
    pred = m.predict(X_test)
    print(name, confusion_matrix(y_test, pred).tolist())
    rows.append([name, accuracy_score(y_test, pred) * 100])

model_acc = pd.DataFrame(rows, columns=['Model', 'Accuracy']).sort_values('Accuracy', ascending=False)
print(model_acc)
