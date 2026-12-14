EXP 3 - DATASET NOT INCLUDED (about 1.2 GB)

Download "Pneumonia X-Ray Images" by Paulo Breviglieri from Kaggle:
  https://www.kaggle.com/datasets/pcbreviglieri/pneumonia-xray-images
(Download button, or:  kaggle datasets download -d pcbreviglieri/pneumonia-xray-images)

Unzip it into THIS folder as "pneumonia_revamped", so you get:
  Exp3_Pneumonia_CNN/pneumonia_revamped/train/NORMAL, train/PNEUMONIA
  Exp3_Pneumonia_CNN/pneumonia_revamped/val/...
  Exp3_Pneumonia_CNN/pneumonia_revamped/test/...
(Expected: train 4192, val 1040, test 624 images.)

For the single-image prediction cell, copy any X-ray (e.g. one from test/PNEUMONIA)
into this folder and name it my_xray.jpeg.

The code uses 150x150 images and 5 epochs so it runs on a CPU. The original used 500x500 on a GPU.

Streamlit app: after the notebook saves cnn_pneumonia.keras, run in a terminal from this folder:
  streamlit run webapp.py
and open http://localhost:8501
