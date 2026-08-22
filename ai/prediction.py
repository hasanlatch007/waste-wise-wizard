import os
import keras
import numpy as np

AI_MODEL_PATH = os.getcwd() + "/resources/ai_model/Recycle_AI.keras"

def predict(img_path):
    img = keras.preprocessing.image.load_img(img_path, target_size=(
        180, 180), color_mode='grayscale')  # Adjust the target size according to your model's input shape
    img_array = keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    model = keras.models.load_model(AI_MODEL_PATH)
    predictions = model.predict(img_array)
    custom_labels = ["metal", "plastic", "trash"]

    # Get the index with the highest probability
    predicted_class_index = np.argmax(predictions[0])

    # Print the predicted category and its probability
    predicted_category = custom_labels[predicted_class_index]
    probability = predictions[0][predicted_class_index]
    # print(f"Predicted Category: {predicted_category}")
    # print(f"Probability: {probability:.2f}")
    return predicted_category
