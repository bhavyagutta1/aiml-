from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

MODEL_PATH = os.path.join(os.getcwd(), 'model', 'spoilage_cnn.h5')

def predict_image(img_path):
    # Safe fallback if model missing
    if not os.path.exists(MODEL_PATH):
        return ("Unknown (model missing)", 0.0)
    model = load_model(MODEL_PATH)
    img = image.load_img(img_path, target_size=(128,128))
    arr = image.img_to_array(img)/255.0
    arr = np.expand_dims(arr, axis=0)
    preds = model.predict(arr)[0]
    idx = int(np.argmax(preds))
    labels = ['Fresh','Spoiling','Spoiled']
    return (labels[idx], float(preds[idx]))
