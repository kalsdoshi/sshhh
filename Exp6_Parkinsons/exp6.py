import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, cohen_kappa_score, recall_score

# 1. Load + explore
df = pd.read_csv('parkinsons.data')
print(df.shape)                       # (195, 24)
print(df['status'].value_counts())    # 1 = Parkinson's (147), 0 = healthy (48)
df['status'].hist()
plt.show()
sns.barplot(x='status', y='HNR', data=df)
plt.show()

# 2. Features / target
df = df.drop(columns='name')
X = df.drop(columns='status')
Y = df['status']

# 3. Split + scale
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=40)
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# 4. Six models, same evaluation
models = {'Logistic Regression': LogisticRegression(max_iter=1000),
          'Random Forest': RandomForestClassifier(random_state=0),
          'Decision Tree': DecisionTreeClassifier(random_state=0),
          'Naive Bayes': GaussianNB(),
          'KNN': KNeighborsClassifier(),
          'SVM (linear)': SVC(kernel='linear')}
for name, m in models.items():
    m.fit(X_train, Y_train)
    train_acc = accuracy_score(Y_train, m.predict(X_train))
    pred = m.predict(X_test)
    print(f'{name}: train {train_acc:.3f} | test {accuracy_score(Y_test, pred):.3f} | '
          f'recall {recall_score(Y_test, pred):.3f} | kappa {cohen_kappa_score(Y_test, pred):.3f} | '
          f'wrong {(pred != Y_test).sum()}/{len(Y_test)}')
    print(confusion_matrix(Y_test, pred))
