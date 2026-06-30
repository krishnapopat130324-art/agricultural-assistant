# 🌾 KrishiVaani - AI Agricultural Assistant

### AI-Powered Crop Disease Detection, Weather Intelligence & Smart Farming Guidance

KrishiVaani (कृषि वाणी) is an intelligent agricultural assistant designed to support farmers, agronomists, and agricultural enthusiasts with modern AI-powered tools. The platform combines crop disease detection, real-time weather updates, multilingual agricultural guidance, and market insights into a single easy-to-use application.

Built with Artificial Intelligence and Machine Learning, KrishiVaani aims to make smart farming technologies more accessible and practical for agricultural communities.

---

## ✨ Features

### 🔬 AI Disease Detection

* Upload crop leaf images for instant disease diagnosis
* MobileNetV2-powered disease classification
* Support for 38 disease classes from the PlantVillage dataset
* Treatment recommendations and prevention guidance
* Confidence score for every prediction

### 💬 AI Agricultural Advisor

* Intelligent farming conversations using RAG architecture
* Context-aware agricultural recommendations
* Multilingual support:

  * English
  * Hindi
  * Gujarati
  * Tamil
* Assistance with crops, irrigation, fertilizers, and pest management

### 🌤️ Real-Time Weather Intelligence

* Automatic location detection using GPS or IP
* Weather search for any city worldwide
* Temperature, humidity, wind speed, and weather conditions
* Quick access to major agricultural regions

### 💰 Crop Market Insights

* Crop price information for major commodities
* Minimum, maximum, and average market prices
* Easily extendable to live government APIs and mandi datasets

### 🎨 Modern User Experience

* Responsive design for mobile and desktop devices
* Nature-inspired agricultural theme
* Simple and intuitive interface for farmers of all experience levels

---

## 🛠️ Technology Stack

### Backend

| Technology  | Purpose                    |
| ----------- | -------------------------- |
| Python 3.9+ | Core programming language  |
| Flask       | Backend web framework      |
| Flask-CORS  | Cross-origin communication |
| Requests    | External API communication |

### Frontend

| Technology       | Purpose                            |
| ---------------- | ---------------------------------- |
| HTML5            | Application structure              |
| CSS3             | Styling and responsiveness         |
| JavaScript (ES6) | Interactivity and dynamic behavior |
| Google Fonts     | Typography                         |

### Machine Learning

| Technology           | Purpose                                  |
| -------------------- | ---------------------------------------- |
| MobileNetV2          | Crop disease classification              |
| PyTorch              | Model development and training           |
| PlantVillage Dataset | Training dataset with 38 disease classes |

### APIs & Services

| Service                 | Purpose                     |
| ----------------------- | --------------------------- |
| wttr.in                 | Weather information         |
| ipapi.co                | IP-based location detection |
| Browser Geolocation API | GPS location access         |

---

## 🚀 Installation

### Prerequisites

* Python 3.9+
* Git
* pip

### Clone Repository

```bash
git clone https://github.com/krishnapopat130324-art/agricultural-assistant.git
cd agricultural-assistant
```

### Create Virtual Environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🎯 How to Use

### 1️⃣ Disease Detection

* Upload a crop leaf image
* Click **Analyze Disease**
* View prediction results, confidence score, treatment suggestions, and prevention methods

### 2️⃣ AI Agricultural Chat

Ask questions related to:

* Crop cultivation
* Diseases and pests
* Fertilizers
* Irrigation methods
* Organic farming
* Market trends

### 3️⃣ Weather Information

* Allow location access for automatic weather updates
* Search weather information for any city
* Monitor temperature, humidity, and wind conditions

### 4️⃣ Market Prices

* View crop price information
* Compare minimum and maximum rates
* Track agricultural commodity trends

---

## 📁 Project Structure

```text
agricultural-assistant/
│
├── app.py
├── disease_detector.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── notebooks/
    └── train_model.ipynb
```

---

## ⚙️ Configuration

Optional environment variables:

```env
GEMINI_API_KEY=your_api_key_here
OPENWEATHER_API_KEY=your_api_key_here
```

Supported AI options:

* Rule-Based Responses
* Google Gemini API
* Ollama Local Models

Supported Weather Providers:

* wttr.in
* OpenWeatherMap

---

## 📊 Example Capabilities

✅ Detect plant diseases from leaf images

✅ Provide multilingual farming assistance

✅ Deliver weather intelligence for farming decisions

✅ Support crop management recommendations

✅ Display agricultural market prices

✅ Operate as a unified smart farming platform

---

## 🎯 Skills Demonstrated

* Artificial Intelligence
* Machine Learning
* Computer Vision
* Retrieval-Augmented Generation (RAG)
* Flask Development
* REST API Development
* Frontend Development
* Agricultural Technology
* Multilingual AI Systems
* Full Stack Development

---

## 👨‍💻 Developer

**Krishna Popat**

---

### 🌾 Empowering Agriculture Through Artificial Intelligence

Building technology solutions that make farming smarter, more accessible, and more efficient for everyone.
