# 🫁 Lung Cancer Prediction using Machine Learning (KNN)

## 📌 Project Overview

This project focuses on building a Machine Learning classification model to predict the target class (`Result`) using the **K-Nearest Neighbors (KNN)** algorithm.

The project demonstrates the complete ML workflow, including data exploration, preprocessing, feature scaling, model training, evaluation, and model serialization. A Streamlit interface is also provided to demonstrate predictions.

## 🎯 Objectives

- Explore and understand the dataset.
- Perform data cleaning and preprocessing.
- Analyze relationships between numerical features.
- Build a classification model using KNN.
- Evaluate model performance.
- Save the trained model for future predictions.
- Provide an interactive interface using Streamlit.

## 📂 Dataset Information

The project uses the `lung_cancer_examples.csv` dataset.

**Features used for prediction:**

| Feature | Description |
|---|---|
| Age | Age of the individual |
| Smokes | Smoking-related feature |
| AreaQ | Dataset feature representing AreaQ |
| Alcohol | Alcohol-related feature |
| Result | Target classification label |

The `Name` and `Surname` columns are removed before model training.

**Note:** The dataset does not document the units or detailed definitions of all input features.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Pickle

## 🔍 Project Workflow

### 1. Data Loading
- Imported the dataset using Pandas.
- Examined the dataset using DataFrame operations.

### 2. Exploratory Data Analysis (EDA)
- Checked data types using `df.dtypes`.
- Identified missing values.
- Checked duplicate records.
- Visualized numerical feature correlations using a heatmap.

### 3. Data Preprocessing
- Removed unnecessary columns (`Name` and `Surname`).
- Separated independent and dependent variables.
- Split the dataset into training and testing sets.

### 4. Feature Scaling
Applied **StandardScaler** to standardize numerical features before training the KNN model.

### 5. Model Building

Implemented the **K-Nearest Neighbors (KNN)** classification algorithm.

Model configuration:
- Algorithm: KNN
- Number of Neighbors (K): 7
- Train-Test Split: 80:20
- Random State: 1

### 6. Model Evaluation

Evaluated the model using:

- Accuracy Score
- Confusion Matrix
- Confusion Matrix Visualization

The original notebook achieved **100% test accuracy** on its four test samples.

This result should not be interpreted as reliable real-world model performance because the test set is extremely small.

### 7. Model Serialization

Used Pickle to save the trained model and scaler:

- `knn_lung.sav`
- `scaler_lung.sav`

These files can be loaded later to make predictions without retraining the model.

## 📊 Machine Learning Algorithm

### K-Nearest Neighbors (KNN)

KNN is a supervised Machine Learning algorithm used for classification and regression.

It classifies a new observation based on the majority class among its nearest neighbors.

In this project, KNN is configured with K = 7.

## 📁 Project Structure

```text
Lung-Cancer-Prediction-ML/
│
├── app.py
├── train_model.py
├── lung_cancer_examples.csv
├── lungstreamlit.ipynb
├── knn_lung.sav
├── scaler_lung.sav
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/anaswaraashokan/Lung-Cancer-Prediction-ML.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Lung-Cancer-Prediction-ML
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

### Step 5: Train the Model Again (Optional)

```bash
python train_model.py
```

## 🚀 Future Improvements

- Use a larger and more representative dataset.
- Perform cross-validation.
- Compare multiple classification algorithms.
- Improve model evaluation using precision, recall, and F1-score.
- Improve the Streamlit user interface.
- Add more comprehensive data visualizations.

## ⚠️ Disclaimer

This project is developed strictly for educational purposes and Machine Learning practice.

The dataset and model are not clinically validated. The predictions must not be used for medical diagnosis, treatment decisions, or assessment of an individual's actual lung cancer risk.

Always consult qualified healthcare professionals for medical concerns.

## 👩‍💻 Author

**Anaswara Ashokan**

GitHub: [anaswaraashokan](https://github.com/anaswaraashokan)

---

⭐ If you find this project useful, feel free to star the repository!

#MachineLearning #Python #DataScience #KNN #ScikitLearn #Streamlit
