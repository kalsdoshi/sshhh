AI & ML IN HEALTHCARE - LAB CODE AND DATASETS
==============================================

One folder per experiment. Each folder has:
  expN.ipynb  - Jupyter notebook (one cell per numbered step)
  expN.py     - the same code as a plain script
  dataset     - beside the notebook, so the code runs as-is

Open a notebook in Jupyter from inside its own folder, then
Kernel -> Restart & Run All.

FOLDERS
-------
00_Skeleton                     skeleton.py - the 7-step pattern (Load, Explore, Clean, Split, Scale, Train, Evaluate)
Exp1_Breast_Cancer              data.csv (569 x 33)                      INCLUDED
Exp2_Brain_MRI_EDA              BraTS-Data/imagesTr + labelsTr (3 scans)  INCLUDED
Exp3_Pneumonia_CNN              chest X-rays (~1.2 GB)                   NOT INCLUDED - see Exp3 README.txt
Exp4_Heart_Disease              heart-1.csv (303 x 14)                   INCLUDED
Exp5_Medical_NER                mtsamples.csv (4999 rows)                INCLUDED (scispaCy models: see Exp5 README.txt)
Exp6_Parkinsons                 parkinsons.data (195 x 24)               INCLUDED
Exp7_Sentiment_Analysis         Health_and_Personal_Care_5.json          NOT INCLUDED - see Exp7 README.txt
Exp8_Explainable_AI_Diabetes    diabetes.csv (768 x 9)                   INCLUDED

SETUP (main environment, all experiments except 5)
--------------------------------------------------
pip install -r requirements.txt
Then, with internet, once (Exp 7 needs it):
python -c "import nltk; [nltk.download(p) for p in ['stopwords','punkt','punkt_tab','wordnet']]"

Exp 5 needs its own environment (scispaCy needs numpy < 2): see Exp5_Medical_NER/README.txt.

TESTED RESULTS (these notebooks, run on the included data)
----------------------------------------------------------
Exp 1  Logistic regression: accuracy 0.965, F1 / precision / recall 0.957, confusion [[65, 2], [2, 45]]
Exp 2  Image (240, 240, 155, 4), labels (240, 240, 155) with classes [0, 1, 2, 3]
Exp 4  LR 85.7%  KNN(k=12) 84.6%  RF 80.2%  SVM 80.2%  DT 70.3%   (LR confusion [[35, 9], [4, 43]])
Exp 6  (scaled, random_state=0) test accuracy: DT 92.3% (kappa 0.79), KNN 92.3% (0.75), SVM 92.3% (0.73, recall 1.00),
       RF 87.2% (0.62), LR 84.6% (0.53), Naive Bayes 69.2% (0.39). DT and RF: 100% train accuracy (overfitting).
Exp 8  LR 75.5%, RF 77.1%; RF without SkinThickness 77.1%, confusion [[106, 19], [25, 42]] (diabetic recall 42/67 = 0.63), AUC 0.84 (from probabilities)
Exp 3, 5, 7  not run here (datasets / models could not be downloaded in the build environment) - code is syntax-checked
       and was tested on stand-in data.

Always write the numbers YOUR run prints on the answer sheet. Library versions can shift them slightly.

Dataset sources: Kaggle uciml/breast-cancer-wisconsin-data; Medical Segmentation Decathlon BraTS (via
github.com/hardik0/AI-for-Medicine-Specialization); Kaggle pcbreviglieri/pneumonia-xray-images; UCI Heart Disease
(Cleveland, Kaggle "heart attack analysis" column names); Kaggle tboyle10/medicaltranscriptions; UCI Parkinsons;
Amazon review data (McAuley); Pima Indians Diabetes.
