# 🏠 Airbnb Price Prediction (ML + Flask)

## 📌 Project Overview

This project predicts Airbnb listing prices using Machine Learning.
It includes data preprocessing, model training, evaluation, and a Flask web app for real-time predictions.

---

## 📂 Project Structure

```
DIGITIVITY/
│
├── data/
│   └── airbnb.csv              # Dataset
│
├── templates/
│   └── index.html             # Frontend (Flask UI)
│
├── air_bnb.ipynb              # Jupyter Notebook (ML workflow)
├── app.py                     # Flask application
├── airbnb_price_model.pkl     # Trained ML model
├── columns.pkl                # Feature column order
```

---

## ⚙️ Technologies Used

* Python
* Pandas, NumPy
* Matplotlib, Seaborn
* Scikit-learn
* Flask

---

## 🔄 Workflow

### 1. Data Preprocessing

* Handled missing values
* Removed outliers using IQR method
* Dropped unnecessary columns

### 2. Exploratory Data Analysis

* Price distribution
* Room type vs price

### 3. Feature Engineering

* Label encoding for categorical features

### 4. Model Training

* Linear Regression
* Decision Tree
* Random Forest

### 5. Model Evaluation

* MAE, RMSE, R² Score
* Random Forest performed best

### 6. Model Saving

* Saved model using joblib
* Saved feature columns for deployment

### 7. Deployment

* Built Flask web app
* User inputs → Model prediction → Output price

---

## 🚀 How to Run

### ▶️ Run Notebook

Open:

```
air_bnb.ipynb
```

### ▶️ Run Flask App

```bash
python app.py
```

Then open:

```
http://127.0.0.1:5000/
```

---

## 📊 Output

* Predicts Airbnb price based on user inputs
* Displays result in web interface

---

## 💡 Key Insights

* Location and room type strongly influence price
* Outlier removal improved accuracy
* Random Forest gave best performance

---

## 🏁 Conclusion

This project demonstrates a complete end-to-end machine learning pipeline, including deployment using Flask.
The model can predict Airbnb prices in real time based on user inputs.

---

## 🙌 Author

**MALAI RAJ R**
"# DIGITIVITY_TASKS" 
"# DIGITIVITY_TASKS" 
