# 🚗 Uber Weekly Rides Prediction

A **Machine Learning–powered web application** that predicts the **number of weekly Uber rides** based on city-level and economic factors. The project demonstrates **end-to-end ML deployment**, from data handling and model training to a polished Flask-based web interface.

---

## 🌟 Project Highlights

* 📊 Predicts **weekly Uber ride demand** using real-world features
* 🧠 Trained ML model (saved as `model.pkl`)
* 🌐 Interactive **Flask web application**
* 🎨 Modern **glassmorphism UI/UX**
* 📁 Clean and scalable project structure
* 🚀 Beginner-friendly + resume-ready project

---

## 🔍 Features Used for Prediction

| Feature          | Description                         |
| ---------------- | ----------------------------------- |
| Price per Week   | Cost of Uber services per week      |
| Population       | Total population of the city        |
| Monthly Income   | Average monthly income of residents |
| Avg Parking Cost | Average parking cost per month      |

---

## 🛠️ Tech Stack

**Frontend**

* HTML5
* CSS3 (Advanced UI / UX)

**Backend**

* Python
* Flask

**Machine Learning**

* NumPy
* Pickle
* Scikit-learn (model training)

---

## 📂 Project Structure

```
Uber_rides/
│
├── app.py                  # Flask application
├── model.pkl               # Trained ML model
├── taxi.csv                # Dataset
├── ML_model.ipynb          # Model training notebook
│
├── templates/
│   └── index.html          # Frontend UI
│
├── static/
│   └── style.css           # Styling
│
├── venv/                   # Virtual environment
└── README.md               # Project documentation
```

---

## ⚙️ How It Works

1. User enters city and economic details
2. Data is sent to the Flask backend
3. The trained ML model predicts weekly ride demand
4. Prediction is displayed on a modern UI

---

## ▶️ Running the Project Locally

### 1️⃣ Clone the Repository

```bash
https://github.com/Anbuselvan-22/Uber_Rides_Prediction.git
cd uber-rides-prediction
```

### 2️⃣ Create & Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install flask numpy scikit-learn
```

### 4️⃣ Run the Flask App

```bash
python3 app.py
```

### 5️⃣ Open in Browser

```
http://127.0.0.1:5000/
```

---

## 🚀 Future Improvements

* 📈 Demand visualization with charts
* 📱 Fully responsive mobile UI
* 🎯 Prediction confidence score
* ☁️ Cloud deployment (Render / Railway)
* 🔐 Authentication & dashboard

---

## 🎓 Learning Outcomes

* End-to-end ML deployment
* Flask routing & template rendering
* Connecting ML models with web apps
* Designing professional UI/UX
* GitHub-ready project documentation

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---


**If you found this project useful, give it a star 🌟 on GitHub!**
