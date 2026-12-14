import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn import metrics

# 1. Load + find hidden missing values (zeros)
df = pd.read_csv('diabetes.csv')
print(df.shape)
print(df.describe())
print((df[['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']] == 0).sum())

# 2. Few zeros -> mean
few = ['Glucose', 'BloodPressure', 'BMI']
df[few] = df[few].replace(0, np.nan)
df[few] = df[few].fillna(df[few].mean())

# 3. Many zeros (skewed) -> median
many = ['SkinThickness', 'Insulin']
df[many] = df[many].replace(0, np.nan)
df1 = df.copy()
df1[many] = df1[many].fillna(df1[many].median())

# 4. Explore
df1.hist(figsize=(15, 10))
plt.show()
sns.kdeplot(data=df1, x='Glucose', hue='Outcome', fill=True)
plt.show()
sns.heatmap(df1.corr(), annot=True, cmap='RdYlGn')
plt.show()

# 5. Stratified split
X = df1.drop(columns='Outcome')
y = df1['Outcome']
train_X, test_X, train_Y, test_Y = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)

# 6. Logistic regression vs random forest
lr = LogisticRegression(max_iter=1000).fit(train_X, train_Y)
print('LR accuracy:', metrics.accuracy_score(test_Y, lr.predict(test_X)))
rf = RandomForestClassifier(n_estimators=100, random_state=0).fit(train_X, train_Y)
print('RF accuracy:', metrics.accuracy_score(test_Y, rf.predict(test_X)))

# 7. Backward selection: drop the least important feature
print(pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False))
cols = [c for c in X.columns if c != 'SkinThickness']
rf2 = RandomForestClassifier(n_estimators=100, random_state=0).fit(train_X[cols], train_Y)
pred = rf2.predict(test_X[cols])

# 8. Evaluate - (y_true, y_pred) order!
print('Accuracy:', metrics.accuracy_score(test_Y, pred))
print(metrics.confusion_matrix(test_Y, pred))
print(metrics.classification_report(test_Y, pred))

# 9. ROC + AUC from probabilities
prob = rf2.predict_proba(test_X[cols])[:, 1]
print('AUC: %.2f' % metrics.roc_auc_score(test_Y, prob))
fpr, tpr, thresholds = metrics.roc_curve(test_Y, prob)
plt.plot(fpr, tpr, label='ROC')
plt.plot([0, 1], [0, 1], '--')
plt.xlabel('False Positive Rate'); plt.ylabel('True Positive Rate'); plt.legend()
plt.show()

# 10. SHAP explanations
import shap
shap_values = shap.TreeExplainer(rf2)(test_X[cols])
shap.plots.beeswarm(shap_values[:, :, 1])     # global: every patient, class 1 = diabetic
shap.plots.bar(shap_values[:, :, 1])          # global: mean |SHAP| per feature
shap.plots.waterfall(shap_values[0, :, 1])    # local: one patient's prediction explained
shap.plots.force(shap_values[0, :, 1], matplotlib=True)   # local: force plot
