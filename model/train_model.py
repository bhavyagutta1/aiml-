import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument('--data_dir', required=True, help='path to dataset root with subfolders Fresh/Spoiling/Spoiled')
parser.add_argument('--epochs', type=int, default=10)
args = parser.parse_args()

IMG_SIZE = (128,128)
BATCH = 32

train_datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2,
                                   rotation_range=20, horizontal_flip=True, zoom_range=0.1)
train_gen = train_datagen.flow_from_directory(args.data_dir, target_size=IMG_SIZE, batch_size=BATCH,
                                              subset='training', class_mode='categorical')
val_gen = train_datagen.flow_from_directory(args.data_dir, target_size=IMG_SIZE, batch_size=BATCH,
                                            subset='validation', class_mode='categorical')

model = models.Sequential([
    layers.Input(shape=(IMG_SIZE[0], IMG_SIZE[1], 3)),
    layers.Conv2D(32,3,activation='relu'),
    layers.MaxPool2D(),
    layers.Conv2D(64,3,activation='relu'),
    layers.MaxPool2D(),
    layers.Conv2D(128,3,activation='relu'),
    layers.MaxPool2D(),
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dropout(0.4),
    layers.Dense(3, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.summary()

model.fit(train_gen, validation_data=val_gen, epochs=args.epochs)
model.save('model/spoilage_cnn.h5')
