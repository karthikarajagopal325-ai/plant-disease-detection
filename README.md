# 🌿 Plant Disease Detection Using CNN

A web-based **Plant Disease Detection system** that uses a **Convolutional Neural Network (CNN)** to identify plant diseases from leaf images. The application is developed using **Python, TensorFlow/Keras, Django, HTML, CSS, and JavaScript**.

Users can upload an image of a plant leaf through the web application, and the trained CNN model analyzes the image and predicts the corresponding disease.

## 📌 Project Overview

Plant diseases can significantly affect crop production and agricultural productivity. Early identification of diseases helps farmers take appropriate preventive and control measures.

This project provides an automated image-based solution for detecting plant diseases using deep learning. The system processes an uploaded leaf image and uses a trained CNN model to classify the disease.

## ✨ Features

* 🌱 Plant leaf image upload
* 🤖 CNN-based disease classification
* 🔍 Automated disease prediction
* 🌐 Django-based web interface
* 📊 Prediction result display
* 📝 Prediction history
* 💬 Information/support for disease prevention
* 🔐 User registration and login
* 📱 User-friendly web interface

## 🛠️ Technologies Used

### Programming Language

* Python

### Machine Learning & Deep Learning

* TensorFlow
* Keras
* Convolutional Neural Network (CNN)
* NumPy
* OpenCV

### Web Development

* Django
* HTML
* CSS
* JavaScript

### Database

* SQLite

### Development Tools

* Visual Studio Code
* Git
* GitHub

## 🏗️ System Architecture

```text
                ┌─────────────────────┐
                │     User            │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   Django Web App    │
                └──────────┬──────────┘
                           │
                    Upload Leaf Image
                           │
                           ▼
                ┌─────────────────────┐
                │ Image Preprocessing │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   CNN Deep Learning │
                │       Model         │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Disease Prediction  │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   Result Display    │
                └─────────────────────┘
```

## 📂 Project Structure

```text
plant_disease_detection/
│
├── detection/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── cnn_algorithm.py
│   ├── ml_logic.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── plant_disease_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
│   ├── base.html
│   ├── detection/
│   │   ├── home.html
│   │   ├── predict.html
│   │   ├── about.html
│   │   ├── contact.html
│   │   └── history.html
│   │
│   └── registration/
│       ├── login.html
│       └── register.html
│
├── manage.py
├── train_model.py
├── test_prediction.py
├── download_dataset.py
├── class_indices.json
├── requirements.txt
└── .gitignore
```

## 🔄 How It Works

### 1. Image Upload

The user uploads an image of a plant leaf through the Django web interface.

### 2. Image Preprocessing

The uploaded image is processed and converted into the required format before being passed to the deep learning model.

### 3. CNN Prediction

The processed image is given to the trained CNN model. The model extracts visual features from the leaf and predicts the corresponding disease class.

### 4. Result Generation

The predicted disease is displayed to the user through the Django application.

### 5. History

Prediction information can be stored and viewed through the application's prediction history functionality.

## 🧠 CNN Model

The project uses a **Convolutional Neural Network (CNN)** for image classification.

A CNN is particularly suitable for this task because it can automatically learn visual features such as:

* Leaf patterns
* Color variations
* Spots
* Lesions
* Texture
* Disease-related visual characteristics

The training process is implemented in:

```text
train_model.py
```

The prediction-related functionality is handled through the application's machine-learning modules.

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have the following installed:

* Python 3.x
* Git
* pip

### 1. Clone the Repository

```bash
git clone https://github.com/karthikarajagopal325-ai/plant-disease-detection.git
```

### 2. Navigate to the Project

```bash
cd plant-disease-detection
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

#### Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, you can activate the environment using Command Prompt:

```cmd
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Django Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## 🧪 Testing the Model

The project contains:

```text
test_prediction.py
```

which can be used to test the prediction functionality.

Run:

```bash
python test_prediction.py
```

## 🎯 Applications

This system can be useful for:

* 🌾 Agricultural disease monitoring
* 👨‍🌾 Supporting farmers in early disease identification
* 🔬 Agricultural research
* 🌱 Smart farming applications
* 🤖 AI-based agriculture solutions

## 🚀 Future Enhancements

Possible future improvements include:

* 📱 Mobile application integration
* ☁️ Cloud deployment
* 🌍 Support for additional plant species
* 🧠 Improved CNN architectures
* 📈 More detailed prediction confidence scores
* 🌐 Multilingual support
* 💬 Advanced AI-based disease prevention recommendations
* 📷 Real-time camera-based disease detection

## 👩‍💻 Developer

**Karthika Rajagopal**

Integrated MSc Computer Science — Artificial Intelligence & Machine Learning

GitHub:
https://github.com/karthikarajagopal325-ai

## 📄 License

This project is developed for **academic and educational purposes**.

---

⭐ If you find this project useful, consider giving the repository a star!
