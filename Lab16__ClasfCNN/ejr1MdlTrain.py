import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models 

T_DATA_DIR = "Vision\Datasets\Dataset_EscalerasRampas\Train";
V_DATA_DIR = "Vision\Datasets\Dataset_EscalerasRampas\Val";
IMG = 128;
BATCH = 8;
EPOCHS = 5;

#Dataset loading
trnDataset = tf.keras.preprocessing.image_dataset_from_directory(
    T_DATA_DIR,
    image_size=(IMG, IMG),
    batch_size=BATCH,
    shuffle=True
)
valDataset = tf.keras.preprocessing.image_dataset_from_directory(
    V_DATA_DIR,
    image_size=(IMG, IMG),
    batch_size=BATCH,
    shuffle=True
)

#Class names
class_names = trnDataset.class_names
print("Classes: ", class_names)

trnDataset = trnDataset.prefetch(tf.data.AUTOTUNE)
valDataset = valDataset.prefetch(tf.data.AUTOTUNE)

#Codign the convolutional neural network
model = models.Sequential([
    layers.Input((IMG,IMG,3)),
    layers.Rescaling(1./255),
    layers.Conv2D(16, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(32, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(32, activation='relu'),
    layers.Dense(2, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])
model.summary()

#Training the model
trained_model = model.fit(
    trnDataset,
    validation_data=valDataset,
    epochs=EPOCHS
)

#Saving the model
model.save("Vision\modelosEntrenados\stairs_ramps_model.h5")
print("Model saved as stairs_ramps_model.h5")