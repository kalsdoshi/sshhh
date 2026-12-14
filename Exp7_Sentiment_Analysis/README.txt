EXP 7 - DATASET NOT INCLUDED

The notebook needs Health_and_Personal_Care_5.json in THIS folder.

Easiest: the GitLab repo your original notebook used:
  git clone https://gitlab.com/sayantan.world98/sentiment-analysis-amazon-health-and-personal-care.git
then copy  dataset/Health_and_Personal_Care_5.json  into this folder.

Expected: 346,355 reviews (5-star 211,633 / 4-star 68,168 / 3-star 33,254 / 2-star 16,754 / 1-star 16,546).
The code samples 50,000 reviews after removing 3-star ones, to stay fast on a lab PC.

NLTK data (stopwords, punkt, punkt_tab, wordnet) must be downloaded once with internet:
  python -c "import nltk; [nltk.download(p) for p in ['stopwords','punkt','punkt_tab','wordnet']]"
