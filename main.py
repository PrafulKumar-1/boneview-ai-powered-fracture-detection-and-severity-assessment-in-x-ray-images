import numpy as np
import pandas as pd
import skimage.io as io
import skimage.transform as transform
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

# Generate synthetic data (replace with actual X-ray image loading and preprocessing)
def generate_synthetic_data(num_samples=100, image_size=64):
    images = np.random.rand(num_samples, image_size, image_size, 1)  # Grayscale images
    labels = np.random.randint(0, 3, num_samples)  # 0: No fracture, 1: Minor fracture, 2: Severe fracture
    return images, labels

# Load and preprocess data (replace with actual data loading)
images, labels = generate_synthetic_data()

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42)

# Define the model
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(64, 64, 1)),
    MaxPooling2D((2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(64, activation='relu'),
    Dropout(0.5),
    Dense(3, activation='softmax')  # 3 classes: No, Minor, Severe
])

# Compile the model
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# Train the model
history = model.fit(X_train, y_train, epochs=10, validation_data=(X_test, y_test))

# Evaluate the model
loss, accuracy = model.evaluate(X_test, y_test)
print(f"Test Loss: {loss:.4f}")
print(f"Test Accuracy: {accuracy:.4f}")

# Make predictions (example)
predictions = model.predict(X_test)
predicted_classes = np.argmax(predictions, axis=1)

# Visualize results (example)
num_examples = 5
plt.figure(figsize=(12, 4))
for i in range(num_examples):
    plt.subplot(1, num_examples, i + 1)
    plt.imshow(X_test[i].reshape(64, 64), cmap='gray')
    plt.title(f"Actual: {y_test[i]}\nPredicted: {predicted_classes[i]}")
    plt.axis('off')
plt.show()

# Save the model (optional)
model.save("fracture_detection_model.keras")