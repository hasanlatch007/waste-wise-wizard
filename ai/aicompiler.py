import os

os.environ["KERAS_BACKEND"] = "tensorflow"
import keras
from matplotlib import pyplot as plt

data_dir = os.getcwd() + "/resources/complete_dataset/"
epochs = 30
batch_size = 128
img_height = 180
img_width = 180
#
train_ds, val_ds = keras.utils.image_dataset_from_directory(
    data_dir,
    validation_split=0.2,
    color_mode='grayscale',
    subset="both",
    seed=1337,
    image_size=(img_height, img_width),
    batch_size=batch_size,
)

num_classes = 3

train_ds = train_ds.cache().shuffle(1000)
val_ds = val_ds.cache()

data_augmentation = keras.Sequential(
    [
        keras.layers.Rescaling(1. / 255),
        keras.layers.RandomFlip("horizontal_and_vertical",
                                input_shape=(img_height,
                                             img_width,
                                             3)),
        keras.layers.RandomRotation(0.1),
        keras.layers.RandomZoom(0.1),
    ]
)

model = keras.Sequential([
    data_augmentation,
    keras.layers.Conv2D(16, 3, padding='same', activation='relu'),
    keras.layers.MaxPooling2D(),
    keras.layers.Conv2D(32, 3, padding='same', activation='relu'),
    keras.layers.MaxPooling2D(),
    keras.layers.Conv2D(64, 3, padding='same', activation='relu'),
    keras.layers.MaxPooling2D(),
    keras.layers.Dropout(0.2),
    keras.layers.Flatten(),
    keras.layers.Dense(128, activation='relu'),
    keras.layers.Dense(num_classes)
])
#
model.compile(optimizer='adam',
              loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True),
              metrics=['accuracy'])

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=epochs
)

evaluation = model.evaluate(val_ds)
print("Validation Accuracy: {:.2f}%".format(evaluation[1] * 100))

acc = history.history['accuracy']
val_acc = history.history['val_accuracy']

loss = history.history['loss']
val_loss = history.history['val_loss']

epochs_range = range(epochs)

plt.figure(figsize=(8, 8))
plt.subplot(1, 2, 1)
plt.plot(epochs_range, acc, label='Training Accuracy')
plt.plot(epochs_range, val_acc, label='Validation Accuracy')
plt.legend(loc='lower right')
plt.title('Training and Validation Accuracy')

plt.subplot(1, 2, 2)
plt.plot(epochs_range, loss, label='Training Loss')
plt.plot(epochs_range, val_loss, label='Validation Loss')
plt.legend(loc='upper right')
plt.title('Training and Validation Loss')
plt.show()
model.save("Recycle_AI.keras")
