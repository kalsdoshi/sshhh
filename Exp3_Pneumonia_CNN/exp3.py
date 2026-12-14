import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Input, Conv2D, MaxPooling2D, Flatten, Dense
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from sklearn.utils.class_weight import compute_class_weight
from sklearn.metrics import classification_report, confusion_matrix

# 1. Paths + size (notebook used 500x500, batch 16 on a GPU)
train_path = 'pneumonia_revamped/train'
valid_path = 'pneumonia_revamped/val'
test_path = 'pneumonia_revamped/test'
IMG, BATCH = 150, 32

# 2. Generators: augment train only, rescale everything
train_gen = ImageDataGenerator(rescale=1./255, shear_range=0.2, zoom_range=0.2, horizontal_flip=True)
test_gen = ImageDataGenerator(rescale=1./255)
train = train_gen.flow_from_directory(train_path, target_size=(IMG, IMG), color_mode='grayscale',
                                      class_mode='binary', batch_size=BATCH)
valid = test_gen.flow_from_directory(valid_path, target_size=(IMG, IMG), color_mode='grayscale',
                                     class_mode='binary', batch_size=BATCH)
test = test_gen.flow_from_directory(test_path, target_size=(IMG, IMG), color_mode='grayscale',
                                    class_mode='binary', batch_size=BATCH, shuffle=False)
print(train.class_indices)     # {'NORMAL': 0, 'PNEUMONIA': 1}

# 3. CNN: 5 x (Conv -> Pool), then Dense layers
cnn = Sequential([
    Input(shape=(IMG, IMG, 1)),
    Conv2D(32, (3, 3), activation='relu'), MaxPooling2D((2, 2)),
    Conv2D(32, (3, 3), activation='relu'), MaxPooling2D((2, 2)),
    Conv2D(32, (3, 3), activation='relu'), MaxPooling2D((2, 2)),
    Conv2D(64, (3, 3), activation='relu'), MaxPooling2D((2, 2)),
    Conv2D(64, (3, 3), activation='relu'), MaxPooling2D((2, 2)),
    Flatten(),
    Dense(128, activation='relu'),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')
])
cnn.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
cnn.summary()

# 4. Class weights + callbacks, then train
weights = compute_class_weight(class_weight='balanced', classes=np.unique(train.classes), y=train.classes)
cw = dict(enumerate(weights))
callbacks = [EarlyStopping(monitor='val_loss', mode='min', patience=3),
             ReduceLROnPlateau(monitor='val_loss', patience=2, factor=0.3, min_lr=1e-6, verbose=1)]
history = cnn.fit(train, epochs=5, validation_data=valid, class_weight=cw, callbacks=callbacks)
pd.DataFrame(history.history).plot()
plt.show()
cnn.save('cnn_pneumonia.keras')

# 5. Evaluate on test
print('Test accuracy:', cnn.evaluate(test)[1] * 100, '%')
preds = cnn.predict(test)
pred_labels = (preds > 0.5).astype(int).ravel()
cm = confusion_matrix(test.classes, pred_labels)
sns.heatmap(cm, annot=True, fmt='d',
            xticklabels=['Pred Normal', 'Pred Pneumonia'], yticklabels=['Normal', 'Pneumonia'])
plt.show()
print(classification_report(test.classes, pred_labels, target_names=['NORMAL', 'PNEUMONIA']))

# 6. Predict one X-ray
cnn = load_model('cnn_pneumonia.keras')
img = image.load_img('my_xray.jpeg', target_size=(IMG, IMG), color_mode='grayscale')
x = np.expand_dims(image.img_to_array(img) / 255, axis=0)
p = cnn.predict(x)[0][0]
print(f'Pneumonia ({p:.2%})' if p >= 0.5 else f'Normal ({1 - p:.2%})')
