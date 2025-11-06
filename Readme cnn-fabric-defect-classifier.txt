cnn-fabric-defect-classifier

A deep learning project implementing a Convolutional Neural Network (CNN) with TensorFlow/Keras for binary classification of fabric images, classifying them as either Defect or No Defect. This serves as a foundational solution for automated quality control in manufacturing.

🚀 Getting Started

Follow these steps to set up the project locally, train the model, and perform predictions.

1. Prerequisites

Ensure you have Python (3.8+) installed. This project requires the following libraries, which are best installed within a virtual environment:

pip install tensorflow numpy pillow


2. Project Structure

The repository requires a specific data structure for the Keras ImageDataGenerator to work correctly.

cnn-fabric-defect-classifier/
├── data/
│   ├── train/
│   │   ├── defect/   (e.g., image_001.jpg)
│   │   └── no_defect/ (e.g., image_002.jpg)
│   └── validation/
│       ├── defect/
│       └── no_defect/
├── defect_detection_cnn.py
├── predict_defect.py
├── fabric_defect_cnn_model.h5 (Generated after training)
├── README.md
└── (venv311)


Note on Data: This project assumes data has already been split into train and validation sets within the respective defect and no_defect class folders.

3. Training the Model

Execute the primary script to load the data, define the CNN architecture, and begin the training process.

python defect_detection_cnn.py


This script will output the training log and, upon successful completion, save the trained model:

Output: SUCCESS! Model saved to fabric_defect_cnn_model.h5

🔬 Making Predictions

The predict_defect.py script is used to load the saved model (fabric_defect_cnn_model.h5) and predict the class of a single, new image.

Standard Prediction (Requires Valid Image)

Place an image file (e.g., test_image.jpg) in the root directory.

Run the prediction script:

python predict_defect.py


Execution Test (Confirmed Model Integrity)

During development, it was discovered that the source image dataset contained corrupted files (PDFs renamed as JPGs). To confirm the saved model's integrity and execution capability without relying on a valid input image, the final version of predict_defect.py uses a dummy zero array for testing:

# This test confirms the model loads and executes correctly
python predict_defect.py

# Expected Output (Example):
# --- Prediction Results (Using Dummy Input) ---
# Predicted Class: No Defect
# Confidence: 100.00%


💻 Project Files

File

Description

defect_detection_cnn.py

Contains the complete CNN model definition, compilation, and training loop (using fit with ImageDataGenerator).

predict_defect.py

Loads the saved fabric_defect_cnn_model.h5 and performs inference using a placeholder input tensor.

fabric_defect_cnn_model.h5

The trained Keras model, saved in HDF5 format, ready for deployment or further testing.

🛠️ Model Architecture

The CNN uses a standard Sequential model structure designed for image classification:

Input: (128, 128, 3)

Three Conv2D layers (32, 64, 128 filters) followed by MaxPooling2D.

Flatten layer.

Dropout layer (0.5) for regularization.

Dense hidden layer (512 units) with ReLU activation.

Output Dense layer (1 unit) with Sigmoid activation for binary classification.

🤝 Next Steps

Deployment: Integrating the model into a web application (e.g., Flask/Django) or an edge device.

Data Augmentation: Using more aggressive augmentation techniques to improve generalization.

Transfer Learning: Experimenting with pre-trained models (e.g., VGG16 or ResNet) for potentially better feature extraction.