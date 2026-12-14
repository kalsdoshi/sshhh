import pandas as pd
import string
import pickle
import nltk
import matplotlib.pyplot as plt
import seaborn as sns
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

for pkg in ['stopwords', 'punkt', 'punkt_tab', 'wordnet']:
    nltk.download(pkg, quiet=True)

# 1. Load + label: 4-5 -> 1 (positive), 1-2 -> 0 (negative), drop 3
df = pd.read_json('Health_and_Personal_Care_5.json', lines=True)
print(df['overall'].value_counts())
df = df[df['overall'] != 3][['reviewText', 'overall']].copy()
df['overall'] = (df['overall'] >= 4).astype(int)
df = df.sample(min(50000, len(df)), random_state=42)    # speed for a lab PC
df['reviewText'] = df['reviewText'].astype(str)

# 2. Preprocess: lower -> no punctuation -> tokens -> stopwords -> lemma
stop = set(stopwords.words('english')) - {'not', 'no', 'nor'}   # keep negations
lem = WordNetLemmatizer()
def process_reviews(review):
    review = review.lower().translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(review)
    return ' '.join(lem.lemmatize(w) for w in tokens if w not in stop and len(w) > 1)
df['processed'] = df['reviewText'].apply(process_reviews)

# 3. Split FIRST, then TF-IDF
X_train, X_test, y_train, y_test = train_test_split(df['processed'], df['overall'],
                                                    test_size=0.2, random_state=42)
vector = TfidfVectorizer(sublinear_tf=True)
X_train = vector.fit_transform(X_train)
X_test = vector.transform(X_test)

# 4. Train + evaluate
lg = LogisticRegression(max_iter=1000)
lg.fit(X_train, y_train)
y_pred = lg.predict(X_test)
print('Train acc:', lg.score(X_train, y_train), '| Test acc:', lg.score(X_test, y_test))
print(classification_report(y_test, y_pred))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='YlGn',
            xticklabels=['Negative', 'Positive'], yticklabels=['Negative', 'Positive'])
plt.xlabel('Predicted'); plt.ylabel('Actual')
plt.show()

# 5. Save, reload, predict new text
pickle.dump(vector, open('vectoriser.pickle', 'wb'))
pickle.dump(lg, open('logisticRegression.pickle', 'wb'))
vectoriser = pickle.load(open('vectoriser.pickle', 'rb'))
model = pickle.load(open('logisticRegression.pickle', 'rb'))
texts = ['Such an amazing trimmer. Completely satisfied with the purchase.',
         'Absolute garbage. Do not buy this.']
pred = model.predict(vectoriser.transform([process_reviews(t) for t in texts]))
print(pd.DataFrame({'text': texts, 'sentiment': ['Positive' if p else 'Negative' for p in pred]}))
