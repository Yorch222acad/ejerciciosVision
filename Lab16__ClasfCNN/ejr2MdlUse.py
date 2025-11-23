import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

#Load the model
model = tf.keras.models.load_model("Vision\modelosEntrenados\stairs_ramps_model.h5")
class_names = ['escalera', 'rampa']

IMG = 128;

def predict_image(path):
    img = image.load_img(path, target_size=(IMG, IMG))
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0) // 255.0

    probs = model.predict(x)
    predicted_class = class_names[np.argmax(probs)]

    print("Probabilities: ",
          dict(zip(class_names, probs[0])))
    print("Prediction: ", predicted_class)

# Image for prediction
predict_image("Vision\Datasets\Dataset_EscalerasRampas\RampTestImg.jpeg")